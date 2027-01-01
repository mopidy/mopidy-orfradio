import logging
from typing import ClassVar

import pykka
from mopidy import backend
from mopidy import config as config_lib
from mopidy.types import UriScheme

from mopidy_orfradio.library import ORFLibraryProvider
from mopidy_orfradio.playback import ORFPlaybackProvider

logger = logging.getLogger(__name__)


class ORFBackend(pykka.ThreadingActor, backend.Backend):
    uri_schemes: ClassVar[list[UriScheme]] = [UriScheme("orfradio")]
    config: config_lib.Config

    def __init__(self, config: config_lib.Config) -> None:
        super().__init__()

        self.config = config

        self.library = ORFLibraryProvider(backend=self)
        self.playback = ORFPlaybackProvider(backend=self)
