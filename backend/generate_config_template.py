from pathlib import Path
from typing import Optional
import sys, os

if __name__ == "__main__":
    MODULE_PARENT_DIR = Path(__file__).parent.resolve()
    sys.path.insert(0, os.path.normpath(MODULE_PARENT_DIR))


from pydantic import Field
from mekeweserver.config import Config

from psyplus import YamlSettingsPlus

OUTPUT_FILE = "config.template.yaml"


class TemplateConfig(Config):
    # Some real defaults depend on the machine that generates the template (hostname, absolute paths).
    # Document machine independent values instead.
    SERVER_HOSTNAME: Optional[str] = Field(
        default="localhost",
        description=Config.model_fields["SERVER_HOSTNAME"].description,
        examples=Config.model_fields["SERVER_HOSTNAME"].examples,
    )
    FRONTEND_FILES_DIR: str = Field(
        default="frontend/.output/public",
        description=Config.model_fields["FRONTEND_FILES_DIR"].description,
    )


yaml_handler = YamlSettingsPlus(TemplateConfig, OUTPUT_FILE)

yaml_handler.generate_config_file(on_exists="overwrite")
