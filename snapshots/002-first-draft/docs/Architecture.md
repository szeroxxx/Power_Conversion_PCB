# Proposed distribution | Pending approval

    Pack through common-port BMS and predefined connector
      -> main fuse -> coordinated reverse, surge, inrush and filter network
      -> protected DC bus and input test point
         + dedicated 19 V converter -> protected Jetson
         + 18 V conversion -> four protected feeds to motor power stages
         + 9 V conversion -> protected STM32 board input
         + 5 V conversion -> five protected driver logic feeds
                          -> protected ultrasonic feed
                          -> protected LED feed
         + protected voltage sense -> divider/filter/clamp -> STM32 ADC

Each power output gets a test point. Confirm sense location against desired pack reading and path drops. ADC connection depends on isolation review.
Compare loaded bus extremes with required output plus converter headroom. Evaluate buck-boost where step-down cannot maintain regulation. Compare shared versus separate motor conversion and LED supply against fault propagation and noise. Resolve braking energy destination including BMS disconnect before selecting protection. Evaluate motor inhibit or load shedding if input limits threaten Jetson continuity.

    Motor stages and local bypass -> high-current return corridor -> power entry
    Jetson and logic returns     -> quiet return corridor        -> conditional join
    ADC reference                -> STM32 local reference

Join only after checking alternate cable returns and isolation requirements. Keep switching loops local and preserve continuous signal references. Diagram describes functional paths only.
