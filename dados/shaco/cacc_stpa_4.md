Losses:
L-1: Loss of human life or serious injury
L-2: Damage to vehicles or infrastructure
L-3: Significant delays or disruptions to traffic flow
L-4: Loss of public trust in automated vehicle technologies
L-5: Environmental damage
L-6: Economic losses due to traffic congestion or accidents

Hazard:
H-1: Vehicles deviate from optimal speed for traffic conditions [L-1, L-2, L-3]
H-2: Vehicles are not positioned properly in their lane or in relation to other vehicles [L-1, L-2]
H-3: Vehicles enter merge area when it is not safe to do so [L-1, L-2, L-3]
H-4: Vehicles operate outside of managed lane parameters [L-1, L-2, L-3, L-4]
H-5: Vehicles do not have adequate spacing between each other [L-1, L-2, L-3]
H-6: Vehicles are in incorrect position for merge into managed lane [L-1, L-2, L-3]
H-7: Vehicles operate at incorrect speed for merge operation [L-1, L-2, L-3]
H-8: Vehicles are not properly coordinated during merge operation [L-1, L-2, L-3]
H-9: Vehicles exit managed lane when it is not safe to do so [L-1, L-2, L-3]
H-10: Vehicles operate outside of designated exit lane area [L-1, L-2, L-3]
H-11: Vehicles are not properly spaced during exit operation [L-1, L-2, L-3]
H-12: Vehicles are not coordinated during exit operation [L-1, L-2, L-3]

Constraints:
SC-1: Vehicles must maintain optimal speed for traffic conditions at all times [H-1]
SC-2: Vehicles must stay within their designated lane and maintain proper spacing from other vehicles [H-2, H-5]
SC-3: Vehicles must only enter the merge area when it is safe to do so and they have proper clearance [H-3]
SC-4: Vehicles must operate within managed lane parameters at all times [H-4]
SC-5: Vehicles must maintain adequate spacing between each other at all times [H-5]
SC-6: Vehicles must be in proper position in the merge lane before attempting to merge [H-6]
SC-7: Vehicles must maintain appropriate speed for the merge operation [H-7]
SC-8: Vehicles must coordinate entry into the managed lane to ensure safe and efficient merging [H-8]
SC-9: Vehicles must only exit the managed lane when it is safe to do so [H-9]
SC-10: Vehicles must remain within the designated exit lane area at all times [H-10]
SC-11: Vehicles must maintain proper spacing during the exit operation [H-11]
SC-12: Vehicles must coordinate their exit from the managed lane to ensure safe and efficient traffic flow [H-12]
