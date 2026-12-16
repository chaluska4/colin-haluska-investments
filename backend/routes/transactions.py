from decimal import Decimal
from typing import Annotated, List

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from .. import models, schemas
from ..database import get_db
from ..dependencies.auth import get_owned_portfolio_or_404
from ..models.transaction import TradeSide
from ..services.trading import get_shares_owned


transactions_router = APIRouter()


def _page(limit: int, offset: int, cap: int = 100) -> tuple[int, int]:
    return min(max(limit, 1), cap), max(offset, 0)


def _to_decimal(value) -> Decimal:
    return Decimal(str(value))


@transactions_router.post(
    "/portfolios/{portfolio_id}/transactions",
    response_model=schemas.TransactionRead,
)
def create_transaction(
    transaction: schemas.TransactionCreate,
    db: Annotated[Session, Depends(get_db)],
    portfolio: Annotated[models.Portfolio, Depends(get_owned_portfolio_or_404)],
):
    portfolio_id = portfolio.id
    side = transaction.transaction_type
    if side not in ("BUY", "SELL"):
        raise HTTPException(status_code=400, detail="transaction_type must be BUY or SELL")

    shares = _to_decimal(transaction.shares)
    price = _to_decimal(transaction.price)
    if shares <= 0 or price <= 0:
        raise HTTPException(status_code=400, detail="shares and price must be greater than 0")
    trade_value = shares * price
    symbol = transaction.symbol.upper()
    user = portfolio.user

    if side == "BUY":
        if _to_decimal(user.cash_balance) < trade_value:
            raise HTTPException(status_code=400, detail="Insufficient cash")
        user.cash_balance = _to_decimal(user.cash_balance) - trade_value
    else:
        owned = Decimal(str(get_shares_owned(portfolio_id, symbol, db)))
        if shares > owned:
            raise HTTPException(status_code=400, detail="Cannot sell more shares than owned")
        user.cash_balance = _to_decimal(user.cash_balance) + trade_value

    new_transaction = models.Transaction(
        user_id=user.id,
        portfolio_id=portfolio_id,
        symbol=symbol,
        side=TradeSide(side),
        shares=float(shares),
        price=price,
    )

    db.add(new_transaction)
    db.commit()
    db.refresh(new_transaction)

    return schemas.TransactionRead.model_validate(new_transaction)


@transactions_router.get(
    "/portfolios/{portfolio_id}/transactions",
    response_model=schemas.TransactionPageResponse,
)
def get_transactions(
    db: Annotated[Session, Depends(get_db)],
    portfolio: Annotated[models.Portfolio, Depends(get_owned_portfolio_or_404)],
    limit: int = 50,
    offset: int = 0,
):
    limit, offset = _page(limit, offset)
    portfolio_id = portfolio.id
    base_query = db.query(models.Transaction).filter(
        models.Transaction.portfolio_id == portfolio_id
    )
    total = base_query.count()
    transactions = (
        base_query
        .order_by(models.Transaction.timestamp.desc())
        .offset(offset)
        .limit(limit)
        .all()
    )
    return schemas.TransactionPageResponse(
        items=[schemas.TransactionRead.model_validate(tx) for tx in transactions],
        total=total,
        limit=limit,
        offset=offset,
    )
