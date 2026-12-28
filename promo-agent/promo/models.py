"""What a promotion decision looks like. Nothing downstream accepts less."""
from pydantic import BaseModel, Field


class Promotion(BaseModel):
    sku: str
    store: str
    discount_pct: int = Field(ge=0, le=50)
    margin_after: float = Field(ge=0.0, le=1.0)
    stock_cover_weeks: float
    reason: str = Field(min_length=10)

    @property
    def is_markdown(self) -> bool:
        return self.discount_pct > 0
