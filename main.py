from datetime import datetime
import os
from utils.logger import get_logger
from processing import analyzer,data_loader,excel_generator
from config import Config
from utils import email_sender

logger = get_logger(__name__)

def main() -> None:
    try:
        Config.validate()
    except ValueError as e:
        logger.error(f"Configuration error: {e}")
        return

    file = input("Enter the filename: ")
    filename = f"Sales_Report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.xlsx"

    input_path = os.path.join(Config.INPUT_DIR, file)
    output_path = os.path.join(Config.OUTPUT_DIR, filename)

    data = data_loader.load_csv(input_path)
    results = analyzer.analyze(data)
    excel_generator.generate_report(results, output_path)

    logger.info(f"Report saved: {output_path}")

    if input("Send report by email? (y/n): ").lower() == "y":
        email_sender.send_report(output_path)
        
if __name__  == "__main__":
    main()