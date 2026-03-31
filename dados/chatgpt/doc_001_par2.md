L1: Loss of life or injury due to crash events on managed lanes
L2: Loss of traffic-flow efficiency resulting in severe congestion on managed lanes
L3: Loss of travel-time reliability for managed-lane users
L4: Loss of toll revenue or financial performance of the managed-lane facility
L5: Loss of public trust and user acceptance of CAV technologies
H1: Inadequate or incorrect speed harmonization commands leading to unsafe speed differentials (leads to L1, L2, L3)
H2: Failure or degradation of V2V/V2I communications (DSRC or equivalent) causing loss of coordination between vehicles and infrastructure (leads to L1, L2, L5)
H3: CACC string instability or improper gap regulation causing rear-end collisions (leads to L1, L2)
H4: Improper gap creation or release timing during cooperative merging at on-ramps (leads to L1, L2, L3)
H5: Mixed-traffic interaction between CAVs and manually driven or nonequipped vehicles resulting in unpredictable behavior (leads to L1, L2, L3)
H6: Inaccurate or delayed traffic-state estimation at the TMC leading to incorrect control decisions (leads to L1, L2, L3)
H7: Excessive CACC string length or improper string splitting/joining disrupting merge operations (leads to L1, L2)
H8: Failure of onboard sensors or OBUs to provide accurate vehicle state data (leads to L1, L2)
H9: Operational policy misalignment (e.g., tolling or eligibility rules) causing overcapacity or underutilization of managed lanes (leads to L2, L4)
C1: Speed-harmonization algorithms shall use validated real-time and historical data to generate safe speed commands (mitigates H1, H6)
C2: Communication systems shall ensure low-latency, reliable V2V and V2I data exchange with redundancy where feasible (mitigates H2)
C3: CACC systems shall enforce minimum and maximum time-gap thresholds and safe fallback modes (mitigates H3, H8)
C4: Cooperative-merge control shall verify gap availability and confirm safe merge trajectories before vehicle release (mitigates H4, H7)
C5: Managed lanes dedicated to CAV/CV operation shall require OBU or VAD registration and compliance (mitigates H5, H6)
C6: TMC systems shall continuously monitor traffic conditions and detect flow breakdown events in real time (mitigates H1, H6)
C7: Maximum CACC string length shall be limited and dynamically managed (mitigates H7)
C8: Vehicles shall revert to safe manual or ACC mode upon detection of communication or sensor failure (mitigates H2, H8)
C9: Operational policies shall be periodically evaluated to ensure alignment with safety, throughput, and revenue goals (mitigates H9, L4)

