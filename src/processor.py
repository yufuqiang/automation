import pandas as pd
import os
import logging
import yaml
from datetime import datetime
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter

class SalesProcessor:
    def __init__(self, config_path):
        self.script_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        self.config = self._load_config(config_path)
        self._setup_logging()
        
    def _load_config(self, path):
        with open(path, 'r') as f:
            return yaml.safe_load(f)

    def _setup_logging(self):
        log_dir = os.path.join(self.script_dir, self.config['paths']['log_dir'])
        os.makedirs(log_dir, exist_ok=True)
        log_file = os.path.join(log_dir, f"automation_{datetime.now().strftime('%Y%m%d')}.log")
        
        logging.basicConfig(
            level=logging.INFO,
            format='%(asctime)s - %(levelname)s - %(message)s',
            handlers=[
                logging.FileHandler(log_file),
                logging.StreamHandler()
            ]
        )
        self.logger = logging.getLogger(__name__)

    def process(self):
        self.logger.info("Starting automation process...")
        
        input_dir = os.path.join(self.script_dir, self.config['paths']['input_dir'])
        files = [f for f in os.listdir(input_dir) if f.endswith('.xlsx') and 'sales' in f] # Simple filter based on config pattern approx
        
        if not files:
            self.logger.warning("No files found to process.")
            return

        all_data = []
        for file in files:
            file_path = os.path.join(input_dir, file)
            try:
                df = pd.read_excel(file_path)
                if self._validate_columns(df, file):
                    df['Source_File'] = file
                    all_data.append(df)
            except Exception as e:
                self.logger.error(f"Failed to process {file}: {e}")

        if all_data:
            merged_df = pd.concat(all_data, ignore_index=True)
            self._generate_report(merged_df)
        else:
            self.logger.warning("No valid data extracted.")

    def _validate_columns(self, df, filename):
        required = self.config['processing']['required_columns']
        missing = [col for col in required if col not in df.columns]
        if missing:
            self.logger.error(f"File {filename} missing columns: {missing}")
            return False
        return True

    def _generate_report(self, df):
        output_dir = os.path.join(self.script_dir, self.config['paths']['output_dir'])
        os.makedirs(output_dir, exist_ok=True)
        
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"{self.config['report']['filename_prefix']}_{timestamp}.xlsx"
        output_path = os.path.join(output_dir, filename)

        # Analysis
        summary_product = df.groupby('Product')[['Amount']].sum().sort_values('Amount', ascending=False).reset_index()
        summary_region = df.groupby('Region')[['Amount']].sum().reset_index()

        try:
            with pd.ExcelWriter(output_path, engine='openpyxl') as writer:
                # Write sheets
                summary_product.to_excel(writer, sheet_name='Product Summary', index=False)
                summary_region.to_excel(writer, sheet_name='Region Summary', index=False)
                df.to_excel(writer, sheet_name='Detailed Data', index=False)
                
                # Apply styling
                self._style_workbook(writer.book)
                
            self.logger.info(f"Report generated successfully: {output_path}")
        except Exception as e:
            self.logger.error(f"Failed to save report: {e}")

    def _style_workbook(self, workbook):
        header_fill = PatternFill(start_color=self.config['report']['styling']['header_color'],
                                  end_color=self.config['report']['styling']['header_color'], fill_type='solid')
        header_font = Font(name=self.config['report']['styling']['font_name'], color="FFFFFF", bold=True)
        
        for sheet in workbook.worksheets:
            # Auto-adjust column width and style headers
            for col in sheet.columns:
                max_length = 0
                column = col[0].column_letter # Get the column name
                
                # Header styling
                cell = sheet[f"{column}1"]
                cell.fill = header_fill
                cell.font = header_font
                cell.alignment = Alignment(horizontal='center')

                for cell in col:
                    try:
                        if len(str(cell.value)) > max_length:
                            max_length = len(str(cell.value))
                    except:
                        pass
                adjusted_width = (max_length + 2)
                sheet.column_dimensions[column].width = adjusted_width
