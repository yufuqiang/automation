import argparse
import os
import sys

# Add src to path to allow imports
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from processor import SalesProcessor

def main():
    parser = argparse.ArgumentParser(description="Automated Sales Reporting Tool")
    parser.add_argument('--config', type=str, default='config/settings.yaml', help='Path to configuration file')
    
    args = parser.parse_args()
    
    config_path = os.path.join(os.path.dirname(__file__), args.config)
    
    if not os.path.exists(config_path):
        print(f"Error: Configuration file not found at {config_path}")
        return

    processor = SalesProcessor(config_path)
    processor.process()

if __name__ == "__main__":
    main()
