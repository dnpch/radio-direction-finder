### Description
## A nearly-constant velocity example ###
# Simple scenario in which a target moves at constant velocity with the addition
# of some random noise, (referred to as a nearly constant velocity model).
import numpy as np
from datetime import datetime, timedelta

## Simulate a target
# Consider a 2D Cartesian scheme where the state vector is
# [x dx/dt dy dy/dt]^T. That is, we wil model the target motion as a position
# and velocity component in each dimension. The units used are unimportant,
# but do need to be consistent.
from stonesoup.types.groundtruth import GroundTruthPath, GroundTruthState
from stonesoup.models.transition.linear import CombinedLinearGaussianTransitionModel, \
                                               ConstantVelocity
