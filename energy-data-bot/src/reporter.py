import os
import logging
import matplotlib.pyplot as plt
from datetime import datetime
from fpdf import FPDF

logger = logging.getLogger(__name__)

class Reporter:
    def __init__(self, output_path):
        self.output_path = output_path

    def generate_chart(self, df, filename):
        #Cria o grafico de Geração vs Consumo com preenchimento para destacar o excedente (crédito) quando a geração é maior que o consumo.
        plt.figure(figsize=(10, 5))
        plt.plot(df['tempo'], df['geracao'], label='Geração (kW)', color='green', marker='o')
        plt.plot(df['tempo'], df['consumo'], label='Consumo (kW)', color='red', linestyle='--')
        plt.fill_between(df['tempo'], df['geracao'], df['consumo'], 
                         where=(df['geracao'] > df['consumo']), 
                         color='lightgreen', alpha=0.3, label='Excedente/Crédito')
        
        plt.title(f"Análise Energética - {filename}")
        plt.legend()
        
        base_name = os.path.splitext(filename)[0]  # remove qualquer extensão
        chart_file = os.path.join(self.output_path, f"chart_{base_name}.png")
        plt.savefig(chart_file)
        plt.close()
        logger.info(f"Gráfico gerado e salvo em {chart_file}")
        return chart_file

    def generate_pdf_report(self, metrics, chart_path, filename):
        #gera o relatorio em PDF
        pdf = FPDF()
        pdf.add_page()
        data_atual = datetime.now().strftime("%d/%m/%Y %H:%M:%S")

        # cabecalho
        pdf.set_font("Arial", 'B', 16)
        pdf.cell(0, 15, "Relatório de Eficiência Energética - RPA Bot - Laiza Rocha", ln=True, align='C')
        pdf.ln(5)
        
        # info do arquivo e data do processamento
        pdf.set_font("Arial", size=12)
        pdf.cell(0, 10, f"Arquivo Processado: {filename}", ln=True)
        pdf.cell(0, 10, f"Data do Processamento: {data_atual}", ln=True)
        pdf.ln(5)
        
        # metricas calculadas
        pdf.set_font("Arial", 'B', 12)
        pdf.cell(0, 10, "Resultados da Análise:", ln=True)
        pdf.set_font("Arial", size=11)
        
        pdf.cell(0, 8, f"- Total Gerado: {metrics['total_gerado_kwh']:.2f} kWh", ln=True)
        pdf.cell(0, 8, f"- Total Consumido: {metrics['total_consumido_kwh']:.2f} kWh", ln=True)
        pdf.set_text_color(0, 128, 0) # Verde para economia
        pdf.cell(0, 8, f"- Economia Real Estimada: R$ {metrics['economia_real_rs']:.2f}", ln=True)
        pdf.set_text_color(0, 0, 128) # Azul para créditos
        pdf.cell(0, 8, f"- Créditos de Energia Gerados: {metrics['creditos_gerados_kwh']:.2f} kWh", ln=True)
        pdf.set_text_color(0, 0, 0) # Volta para preto
        
        pdf.ln(10)
        
        # colocando o grafico no PDF
        pdf.image(chart_path, x=10, w=180)
        
        # Rodapé
        pdf.set_y(-30)
        pdf.set_font("Arial", 'I', 8)
        pdf.cell(0, 10, "Documento gerado automaticamente via Python RPA Bot - Laiza Rocha", align='C')
        
        pdf_file = os.path.join(self.output_path, f"Relatorio_{filename.replace('.csv', '')}.pdf")
        pdf.output(pdf_file)
        logger.info(f"Relatório PDF gerado e salvo em {pdf_file}")
        return pdf_file