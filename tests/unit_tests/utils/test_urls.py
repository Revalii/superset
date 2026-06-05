# Licensed to the Apache Software Foundation (ASF) under one
# or more contributor license agreements.  See the NOTICE file
# distributed with this work for additional information
# regarding copyright ownership.  The ASF licenses this file
# to you under the Apache License, Version 2.0 (the
# "License"); you may not use this file except in compliance
# with the License.  You may obtain a copy of the License at
#
#   http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing,
# software distributed under the License is distributed on an
# "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY
# KIND, either express or implied.  See the License for the
# specific language governing permissions and limitations
# under the License.
import pytest

from superset.utils.urls import is_secure_url


@pytest.mark.parametrize(
    "url,expected",
    [
        ("https://example.com", True),
        ("https://example.com/path?q=1", True),
        ("http://example.com", False),
        ("http://example.com/path", False),
        ("ftp://example.com", False),
        ("", False),
    ],
)
def test_is_secure_url(url: str, expected: bool) -> None:
    assert is_secure_url(url) == expected
