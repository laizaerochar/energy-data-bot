import logging 

logger = logging.getLogger(__name__)


class Processor:
    def __init__(self, tariff=0.85): 
        self.tariff = tariff

    def process_generation_data(self, df):
        # Adicionada uma verificação no início que checa se as colunas geracao e consumo existem no DataFrame. Se não existirem, loga um erro e retorna None.
        if 'geracao' not in df.columns or 'consumo' not in df.columns:
            logger.error("Colunas 'geracao' e/ou 'consumo' não encontradas no DataFrame.")
            return None
        
        # 1. energia usada na hora (seria o autoconsumo)
        # A economia mesmo de verdade é o menor valor entre o que gerou e o que consumiu
        df['autoconsumo'] = df[['geracao', 'consumo']].min(axis=1)
        logger.info(f"Autoconsumo calculado para {len(df)} registros.")
        
        # 2. Excedente (Vai para a rede como crédito)
        df['excedente'] = (df['geracao'] - df['consumo']).clip(lower=0)
        logger.info(f"Excedente calculado para {len(df)} registros.")

        metrics = {
            "total_gerado_kwh": df['geracao'].sum(),
            "total_consumido_kwh": df['consumo'].sum(),
            "economia_real_rs": df['autoconsumo'].sum() * self.tariff,
            "creditos_gerados_kwh": df['excedente'].sum(),
            "pico_geracao": df['geracao'].max()
        }
        return metrics