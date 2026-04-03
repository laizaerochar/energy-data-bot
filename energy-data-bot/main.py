import os
import logging
from src.extractor import Extractor
from src.processor import Processor
from src.reporter import Reporter

# Configuração Central de Logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler("logs/execution.log", mode='a'),
        logging.StreamHandler() # Exibe no terminal também
    ]
)
logger = logging.getLogger("MainOrchestrator")

def run_bot():
    logger.info("Iniciando Energy Data Bot - Automação de Relatórios")
    
    # Inicialização dos Módulos
    extractor = Extractor(input_path='data/input/')
    processor = Processor(tariff=0.85)
    reporter = Reporter(output_path='reports/')
    
    # 1. Carregamento e Validação (Encapsulado)
    # Aqui usamos a lógica que unifica buscar e validar
    valid_data_files = extractor.load_files() 
    
    if not valid_data_files:
        logger.warning("Nenhum arquivo válido encontrado para processamento.")
        return

    for file_path, df in valid_data_files:
        filename = os.path.basename(file_path)
        
        try:
            # 2. Processamento (Usando as chaves novas: total_gerado_kwh)
            metrics = processor.process_generation_data(df)
            logger.info(f"Métricas calculadas para {filename}: {metrics['total_gerado_kwh']:.2f} kWh gerados.")
            
            # 3. Geração de Gráfico
            chart_path = reporter.generate_chart(df, filename)
            
            # 4. Geração do Relatório PDF (Peça que faltava!)
            if chart_path:
                pdf_path = reporter.generate_pdf_report(metrics, chart_path, filename)
                logger.info(f"Pipeline finalizado com sucesso para {filename}. PDF: {pdf_path}")
            else:
                logger.error(f"Falha ao gerar gráfico para {filename}. PDF não será gerado.")
                
        except Exception as e:
            logger.error(f"Erro crítico no fluxo do arquivo {filename}: {e}")

if __name__ == "__main__":
    # Garantir que as pastas existam antes de começar
    for folder in ['data/input', 'logs', 'reports']:
        os.makedirs(folder, exist_ok=True)
        
    run_bot()