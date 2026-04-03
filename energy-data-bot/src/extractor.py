import os
import pandas as pd
import glob
import logging

logger = logging.getLogger(__name__)

class Extractor:
    def __init__(self, input_path):
        self.input_path = input_path
        
    def fetch_new_files(self):
        # Para abrir e listar os arquivos tanto .csv quanto .xlsx na pasta de input e retornar uma lista de caminho dos arquivos encontrados também, usei glob para ambos os formatos:
        files = glob.glob(os.path.join(self.input_path, "*.csv")) + glob.glob(os.path.join(self.input_path, "*.xlsx"))
        logger.info(f"[EXTRACTOR] Encontrados {len(files)} arquivos para processar.")
        return files

    def validate_data(self, file_path):
        # Verifica se o arquivo tem as colunas necessárias (Ex: 'tempo', 'geracao'). Se sim, retorna o dataframe, caso contrário retorna None

        try:
            extensao = os.path.splitext(file_path)[1]
            if extensao == '.csv':
                df = pd.read_csv(file_path)
            else:
                df = pd.read_excel(file_path)
            required_cols = ['tempo', 'geracao']
            if all(col in df.columns for col in required_cols):
                return df
            logger.warning(f"[EXTRACTOR] Arquivo {file_path} inválido ou corrompido.")
            return None
        except Exception as e:
            logger.error(f"[ERROR] Falha ao validar {file_path}: {e}")
            return None
    
    def load_files(self):
        files = self.fetch_new_files()

        #carrega os arquivos validados em dataframes
        dataframes = []
        for file in files:
            df = self.validate_data(file)
            if df is not None:
                dataframes.append((file, df))
        return dataframes