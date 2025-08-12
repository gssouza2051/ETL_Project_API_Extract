from sqlalchemy.orm import declarative_base
from sqlalchemy import Column, Integer, String, DateTime, Float
from datetime import datetime

# cria a classe Base do SQLAlchemy
Base = declarative_base()

class BitcoinPreco(Base):
    """Define a tabela no Banco de Dados"""
    __tablename__ = 'bitcoin_precos'
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    valor = Column(Float, nullable=False)
    criptomoeda = Column(String, nullable=False)
    moeda = Column(String, nullable=False)
    timestamp = Column(DateTime, default=datetime.now)

    def __repr__(self):
        return f"<BitcoinData(valor={self.valor}, criptomoeda={self.criptomoeda}, moeda={self.moeda}, timestamp={self.timestamp})>"