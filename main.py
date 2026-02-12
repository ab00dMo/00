import logging
from settings import Settings

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

logger = logging.getLogger(__name__)

settings = Settings()

logger.info("Application started.")
logger.info(f"App name: {settings.app_name}")
logger.info(f"Debug mode: {settings.debug}")

