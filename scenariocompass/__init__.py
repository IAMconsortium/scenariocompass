import logging
import sys
from importlib.metadata import PackageNotFoundError, version
from pathlib import Path

import yaml

from scenariocompass.climate_categorization import ClimateCategorization  # noqa
from scenariocompass.core import ScenarioCompassProcessor  # noqa
from scenariocompass.emissions_diagnostics import EmissionsDiagnostics  # noqa
from scenariocompass.flagging import (  # noqa
    FeasibilityValidator,
    SustainabilityValidator,
)
from scenariocompass.historical_vetting import HistoricalVetting  # noqa

try:
    __version__ = version("scenariocompass")
except PackageNotFoundError:  # running from a source tree that is not installed
    __version__ = "0.0.0"

here = Path(__file__).parent

try:
    __IPYTHON__  # type: ignore
    _in_ipython_session = True
except NameError:
    _in_ipython_session = False

_sys_has_ps1 = hasattr(sys, "ps1")

# Logging is only configured by default when used in an interactive environment.
# This follows the setup in ixmp4, pyam and nomenclature.
if _in_ipython_session or _sys_has_ps1:
    with open(here / "logging.yaml") as file:
        logging.config.dictConfig(yaml.safe_load(file))
