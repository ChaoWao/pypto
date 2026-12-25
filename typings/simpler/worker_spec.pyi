# Copyright (c) PyPTO Contributors.
# This program is free software, you can redistribute it and/or modify it under the terms and conditions of
# CANN Open Software License Agreement Version 2.0 (the "License").
# Please refer to the License for details. You may not use this file except in compliance with the License.
# THIS SOFTWARE IS PROVIDED ON AN "AS IS" BASIS, WITHOUT WARRANTIES OF ANY KIND, EITHER EXPRESS OR IMPLIED,
# INCLUDING BUT NOT LIMITED TO NON-INFRINGEMENT, MERCHANTABILITY, OR FITNESS FOR A PARTICULAR PURPOSE.
# See LICENSE in the root of the software repository for the full text of the License.
# -----------------------------------------------------------------------------------------------------------
"""Declarative Worker tree surface consumed by PyPTO."""

from collections.abc import Sequence
from typing import Literal

class WorkerSpec:
    level: int | None
    kind: Literal["worker", "sub"]
    worker_id: int | None
    device_id: int | None
    children: tuple[WorkerSpec, ...]
    def __init__(
        self,
        level: int | None = ...,
        *,
        kind: Literal["worker", "sub"] = ...,
        name: str | None = ...,
        worker_id: int | None = ...,
        host: str | None = ...,
        device_id: int | None = ...,
        children: Sequence[WorkerSpec] | None = ...,
    ) -> None: ...
