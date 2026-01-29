"""
Ship Detection Pipeline - Main Entry Point
"""
import argparse
import yaml
from pathlib import Path
import sys
from loguru import logger

# Add src to path
sys.path.insert(0, str(Path(__file__).parent))

from src.pipeline.inference_pipeline import InferencePipeline
from src.pipeline.batch_processor import BatchProcessor


def load_config(config_path: str) -> dict:
    """Load configuration from YAML file"""
    with open(config_path, 'r') as f:
        config = yaml.safe_load(f)
    return config


def setup_logging(config: dict):
    """Setup logging configuration"""
    log_config = config.get('monitoring', {})
    log_level = log_config.get('log_level', 'INFO')
    save_logs = log_config.get('save_logs', True)
    log_dir = log_config.get('log_dir', 'logs')
    
    # Remove default handler
    logger.remove()
    
    # Add console handler
    logger.add(
        sys.stderr,
        format="<green>{time:YYYY-MM-DD HH:mm:ss}</green> | <level>{level: <8}</level> | <level>{message}</level>",
        level=log_level
    )
    
    # Add file handler if enabled
    if save_logs:
        Path(log_dir).mkdir(parents=True, exist_ok=True)
        logger.add(
            f"{log_dir}/ship_detection_{{time}}.log",
            rotation="500 MB",
            retention="10 days",
            level=log_level
        )


def main():
    """Main entry point"""
    parser = argparse.ArgumentParser(description='Ship Detection Pipeline')
    parser.add_argument('--input', required=True, help='Input GeoTIFF file or directory')
    parser.add_argument('--output', required=True, help='Output GeoJSON file or directory')
    parser.add_argument('--config', default='config/config.yaml', help='Path to config file')
    parser.add_argument('--batch', action='store_true', help='Process directory in batch mode')
    parser.add_argument('--resume', action='store_true', help='Resume from checkpoint')
    parser.add_argument('--clear-checkpoint', action='store_true', help='Clear checkpoint before processing')
    
    args = parser.parse_args()
    
    # Load config
    config_path = Path(args.config)
    if not config_path.exists():
        logger.error(f"Config file not found: {config_path}")
        return 1
        
    config = load_config(str(config_path))
    
    # Setup logging
    setup_logging(config)
    
    logger.info("="*60)
    logger.info("Ship Detection Pipeline")
    logger.info("="*60)
    
    # Validate input
    input_path = Path(args.input)
    if not input_path.exists():
        logger.error(f"Input path not found: {input_path}")
        return 1
        
    # Process based on mode
    if args.batch or input_path.is_dir():
        # Batch processing
        logger.info("Running in BATCH mode")
        
        processor = BatchProcessor(config)
        
        # Clear checkpoint if requested
        if args.clear_checkpoint:
            processor.clear_checkpoint()
            
        # Process directory
        stats = processor.process_directory(
            str(input_path),
            args.output
        )
        
        if stats['failed'] > 0:
            return 1
            
    else:
        # Single file processing
        logger.info("Running in SINGLE FILE mode")
        
        pipeline = InferencePipeline(config)
        
        success = pipeline.process_image(args.input, args.output)
        
        if not success:
            return 1
            
    logger.info("Processing complete!")
    return 0


if __name__ == '__main__':
    exit_code = main()
    sys.exit(exit_code)
