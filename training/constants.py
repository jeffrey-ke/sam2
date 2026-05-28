# Copyright (c) Meta Platforms, Inc. and affiliates.
# All rights reserved.

# This source code is licensed under the license found in the
# LICENSE file in the root directory of this source tree.

# Key under which the weighted sum of all loss components is stored. Lives in a
# leaf module so loss functions can reference it without importing the trainer.
CORE_LOSS_KEY = "core_loss"
