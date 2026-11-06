from sqlalchemy import Column, String, DateTime
from datetime import datetime
from backend.app.db.session import Base


class RevokedToken(Base):
    """
    Persistent token revocation model.
    Stores invalidated JWT signatures to ensure token revocation survives
    process restarts and multi-worker distributed deployments.
    """
    __tablename__ = "revoked_tokens"

    token_identifier = Column(String(255), primary_key=True, index=True)
    revoked_at = Column(DateTime, default=datetime.utcnow, nullable=False)

    def __repr__(self):
        return f"<RevokedToken(identifier='{self.token_identifier[:16]}...', at='{self.revoked_at}')>"
