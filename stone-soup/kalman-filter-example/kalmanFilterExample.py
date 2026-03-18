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


# And the clock starts
start_time = datetime.now().replace(microsecond=0)

# Fix our random number generator in order to probe a particular example repeatedly
np.random.seed(1991)

# Create a transition model with CombinedLinearGaussianTransitionModel
q_x = 0.05
q_y = 0.05
transition_model = CombinedLinearGaussianTransitionModel([ConstantVelocity(q_x),
                                                          ConstantVelocity(q_y)])

# A 'truth path' is created starting at (0,0) moving to the NE at one distance unit
# per (time) step in each dimension.
timesteps = [start_time]
truth = GroundTruthPath([GroundTruthState([0, 1, 0, 1], timestamp=timesteps[0])])

num_steps = 20
for k in range(1, num_steps + 1):
    timesteps.append(start_time + timedelta(seconds=k)) # add next timestep to a list of timesteps
    truth.append(GroundTruthState(
        transition_model.function(truth[k-1], noise=True, time_interval=timedelta(seconds=1)), timestamp=timesteps[k]))


# Create an animated plot
from stonesoup.plotter import AnimatedPlotterly
plotter = AnimatedPlotterly(timesteps, tail_length=0.3)
plotter.plot_ground_truths(truth, [0,2])
plotter.fig
plotter.fig.show()

# Check the Fk and Qk matrices (generated over a 1s period)
print(transition_model.matrix(time_interval=timedelta(seconds=1)))
print(transition_model.covar(time_interval=timedelta(seconds=1)))