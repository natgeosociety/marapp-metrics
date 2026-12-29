"""
  Copyright 2018-2020 National Geographic Society

  Use of this software does not constitute endorsement by National Geographic
  Society (NGS). The NGS name and NGS logo may not be used for any purpose without
  written permission from NGS.

  Licensed under the Apache License, Version 2.0 (the "License"); you may not use
  this file except in compliance with the License. You may obtain a copy of the
  License at

      https://www.apache.org/licenses/LICENSE-2.0

  Unless required by applicable law or agreed to in writing, software distributed
  under the License is distributed on an "AS IS" BASIS, WITHOUT WARRANTIES OR
  CONDITIONS OF ANY KIND, either express or implied. See the License for the
  specific language governing permissions and limitations under the License.
"""

import pytest

from marapp_metrics.helpers.config import Config, ConfigurationException


def test_nested_config_fallback(tmp_path):
    path = tmp_path / "metrics.yaml"
    path.write_text("metrics:\n  scale: 0\n  dataset: null\n")
    config = Config(path)
    assert config.get_property("metrics.scale", 300) == 0
    assert config.get_property("other.land_cover.dataset", "fallback") == "fallback"
    assert config.get_property("metrics.dataset.name", 0) == 0
    with pytest.raises(ConfigurationException):
        config.get_property("metrics.absent.name")
