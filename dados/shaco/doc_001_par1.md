Losses:
L-1: Loss of human life or serious injury
L-2: Damage to vehicle or infrastructure
L-3: Reduced efficiency of the transportation system
L-4: Loss of public trust in automated systems
L-5: Environmental impact
L-6: Economic loss due to system disruption
L-7: Breach of personal privacy
L-8: Loss of control of the vehicle
L-9: Non-compliance with traffic laws
L-10: Reduced individual mobility

Hazards:
H-1: Vehicles violate minimum separation distance [L-1, L-2]
H-2: Vehicles deviate from safe operational parameters (speed, acceleration, deceleration) [L-1, L-2, L-3]
H-3: Vehicles enter unsuitable terrain or environmental conditions [L-1, L-2, L-5]
H-4: Vehicles operate without adequate system functionality [L-1, L-2, L-3, L-4]
H-5: Vehicles operate in conflicting directions or trajectories [L-1, L-2, L-3]
H-6: Vehicle states become unpredictable to other vehicles or the infrastructure [L-1, L-2, L-8]
H-7: Vehicles do not stop when required (emergency braking) [L-1]
H-8: Vehicles operate outside of designated lanes or infrastructure [L-2, L-3]
H-9: Vehicles do not maintain proper position in their designated lane [L-2]
H-10: Unauthorized access to vehicle data and controls [L-7, L-4]
H-11: Vehicles operate with incorrect operational parameters [L-1, L-2, L-3]
H-12: Vehicles merge in unsafe conditions [L-1, L-2]
H-13: Vehicles operate with insufficient system connectivity [L-1, L-2, L-3, L-4]
H-14: Vehicles operate in non-compliance with traffic laws [L-9]
H-15: Reduced vehicle maneuverability in dense traffic conditions [L-1, L-2, L-3]

Constraints:
SC-1: Vehicles must maintain minimum separation distance at all times [H-1]
SC-2: Vehicles must operate within safe operational parameters [H-2]
SC-3: Vehicles must only operate in suitable environmental conditions [H-3]
SC-4: Vehicles must have all required system functionalities available before operation [H-4]
SC-5: Vehicles must maintain predictable states at all times [H-6]
SC-6: Vehicles must stop when required (emergency braking must be enabled) [H-7]
SC-7: Vehicles must stay within designated lanes at all times [H-8, H-9]
SC-8: Vehicle data and controls must be protected from unauthorized access [H-10]
SC-9: Vehicles must operate with correct operational parameters [H-11]
SC-10: Vehicles must only merge when conditions are safe [H-12]
SC-11: Vehicles must maintain sufficient system connectivity during operation [H-13]
SC-12: Vehicles must comply with all traffic laws [H-14]
SC-13: Vehicles must maintain sufficient maneuverability in dense traffic conditions [H-15]
