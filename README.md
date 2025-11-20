The dairy sector in India, while valued at INR 7,916 Billion in 2017, faces systemic challenges, primarily driven by a fragmented, unorganized supply chain and high ambient temperatures.1 These factors lead to rapid thermal degradation and subsequent milk spoilage. Current cold chain monitoring solutions, where implemented, typically rely on static temperature logs and fail to account for the dynamic physical stresses inherent in last-mile rural logistics. This deficit in data collection results in non-representative spoilage risk assessments.
The proposed innovation, the Predictive Shelf Life System (PSLS), introduces an advanced machine learning framework, specifically Long Short-Term Memory (LSTM) networks, to accurately predict Remaining Useful Life (RUL) of raw milk. The system utilizes four core dynamic inputs: Mean Kinetic Temperature (MKT), humidity, time since milking, and, crucially, a quantified measure of mechanical degradation derived from travel patterns. This system is designed to provide actionable intelligence that prevents wastage, thereby driving the operational efficiency and resilience of dairy cooperatives.

Works Used:

MILK AND MILK PRODUCTS - FSSAI, accessed November 18, 2025, https://www.fssai.gov.in/upload/uploadfiles/files/Guidance_Document_Milk_14_03_2019.pdf
Transformation of the Dairy Supply Chain Through Artificial Intelligence: A Systematic Review - MDPI, accessed November 18, 2025, https://www.mdpi.com/2071-1050/17/3/982
[2105.09782] Estimation of economic losses due to milk fever and efficiency gains if prevented: evidence from Haryana, India - arXiv, accessed November 18, 2025, https://arxiv.org/abs/2105.09782
ASSESSMENT OF THE COLD CHAIN MARKET IN INDIA - CLASP.ngo, accessed November 18, 2025, https://www.clasp.ngo/wp-content/uploads/2023/06/Assessment-of-the-Cold-Chain-Market-in-India.pdf
Incentives for Milk Cleanliness and Production Quality in Indian Cooperatives | CEGA, accessed November 18, 2025, https://cega.berkeley.edu/collection/incentives-for-milk-cleanliness-and-production-quality-in-indian-cooperatives/
Machine Learning Model for Road Anomaly Detection Using Smartphone Accelerometer Data - IEEE Xplore, accessed November 18, 2025, https://ieeexplore.ieee.org/iel8/6287639/10820123/11072341.pdf
Assessing and Mapping of Road Surface Roughness based on GPS and Accelerometer Sensors on Bicycle-Mounted Smartphones - PMC - NIH, accessed November 18, 2025, https://pmc.ncbi.nlm.nih.gov/articles/PMC5876687/
Predictive shelf life model based on RF technology for improving the management of food supply chain: A case study | Request PDF - ResearchGate, accessed November 18, 2025, https://www.researchgate.net/publication/291385644_Predictive_shelf_life_model_based_on_RF_technology_for_improving_the_management_of_food_supply_chain_A_case_study
Milk Quality Detection Using Machine Learning - MDPI, accessed November 18, 2025, https://www.mdpi.com/2673-4591/107/1/119
Buy Accelerometer Sensors Products Online | Future Electronics, accessed November 18, 2025, https://www.futureelectronics.com/c/semiconductors/analog--sensors--accelerometers/products
Buy IoT-Based Cold Chain Monitoring System - LearnElectronics India, accessed November 18, 2025, https://www.learnelectronicsindia.com/product-page/iot-based-cold-chain-monitoring-system
Wireless Temperature Sensors at Best Price in India - IndiaMART, accessed November 18, 2025, https://dir.indiamart.com/impcat/wireless-sensors.html
MEMSIC Newest Accelerometers - Mouser Electronics, accessed November 18, 2025, https://www.mouser.com/c/n/sensors/motion-position-sensors/accelerometers/?m=MEMSIC
Why India's Cooperative Dairies Should Go Digital, accessed November 18, 2025, https://www.csinc.in/2025/02/10/why-indias-cooperative-dairies-should-go-digital/
Time Series Analysis of Milk Production - RPubs, accessed November 18, 2025, https://rpubs.com/ricardosc/milk-timeseries




Foundational Research Papers: Findings and Gaps

The proposed solution bridges gaps identified across three key domains: predictive microbiology, machine learning applications, and physical logistics studies.
Research Gap Addressed by GPCPM
1. The Effect of Vibrations on Raw Milk Quality 
Warmińska & Kruk (Referenced) / Polish Academy of Sciences Journal
High-frequency vibrations (10–60 Hz) and extended exposure (up to 120 min) negatively affect milk quality independent of temperature. This physical stress increases potential acidity ($\uparrow 0.8^\circ \text{SH}$), decreases thermal stability (up to $\downarrow 40\%$ reduction in coagulation time), and shortens rennet coagulation time (up to $\downarrow 52.5\%$).1
Neglected Physical Stress: This body of work confirms that milk degradation is driven by physical stress (kinematics) in addition to thermal stress. Traditional predictive models focusing only on microbial kinetics (temperature/time) systematically fail to account for this critical physical deterioration.

2. Review of ML in Dairy Supply Chain 
General Review (2003–2023) / ResearchGate
AI is transforming dairy through the use of Artificial Neural Networks (ANN), Deep Learning (DL), and IoT sensors to improve traceability and quality.2 However, adoption faces barriers such as high costs, lack of infrastructure, and insufficient technical training, particularly for small businesses in developing economies.
Adoption Barrier: Confirms the need for a low-cost, high-impact solution that minimizes capital expenditure while delivering maximum predictive value to overcome technical and financial barriers for small businesses.

3. Road Anomaly Detection using Accelerometers 
Study on Road Surface Monitoring (Mexico) / IEEE
Demonstrates that smartphone accelerometers and machine learning (CNNs) can accurately detect road anomalies like potholes (98% accuracy), proving that the International Roughness Index (IRI) can be effectively proxied using consumer-grade vibration data.
Feature Engineering Gap: This provides the technical methodology for quantifying "Travel Patterns." The gap is that prior work focuses on classifying road anomalies for maintenance, not integrating the cumulative kinematic stress score (IRI proxy) into a perishable spoilage prediction model to determine Remaining Shelf Life.

4. AI-Powered Contamination Detection 
Luo and Xiao Group / UConn Research
Developed sensor array technology combined with machine learning to detect eight pathogenic and spoilage bacteria in milk in just two hours with high accuracy (over 98%), a significant improvement over time-consuming laboratory methods.
Prediction vs. Detection: This research focuses on rapid detection of contamination after the fact. The gap is the lack of a system that can predict the time to spoilage (Remaining Useful Life/RUL) before the critical microbial threshold is reached, allowing for prescriptive logistics intervention.

5. Time-Series Forecasting in Indian Dairy 
Research on North Indian Dairy Company 'X' / MDPI
Used ARIMA models to forecast monthly milk production trends to optimize demand-supply dynamics, successfully aligning forecasts with sustainability goals and waste minimization.
Macro vs. Micro Focus: This work focuses on macro-level supply chain optimization and waste reduction via production forecasting. The gap remains at the micro-level—the real-time, asset-specific prediction of product degradation during the turbulent last-mile logistics phase.

6. Predictive Shelf Life via Chemical Sensors 
Smart Logistic Units (SLUs) Study / ResearchGate
Developed shelf life models based on non-destructive chemical markers like Volatile Organic Compounds (VOCs) and $\text{CO}_{2}$ detected by specialized RF-enabled sensors to estimate shelf life.
Sensor Specificity and Cost: This high-tech approach requires specialized chemical sensor arrays, which may be complex and costly to deploy widely in fragmented Indian logistics.9 Furthermore, it doesn't account for the independent physical degradation (kinematics) that impacts milk proteins, which can occur before chemical markers become prominent.

---

## Technical Implementation

### System Architecture

The PSLS implementation consists of four core modules:

1. **Signal Processing & Filtering** (`filter.py`)
   - Bandpass filtering of raw accelerometer data (0.5-20 Hz)
   - Mean Kinetic Temperature (MKT) calculation using Arrhenius kinetics
   - IRI proxy estimation from kinematic stress

2. **Feature Engineering** (`feature-engineering.py`)
   - Static quality prediction using milk attributes (pH, temperature, taste, odor, fat, turbidity, color)
   - Random Forest classifier for baseline quality grading
   - Demonstrates feasibility of mapping quality attributes to grades

3. **Kinematic Stress Calculation** (`ks-calculation.py`)
   - Synthetic accelerometer data generation simulating Indian road conditions
   - Butterworth bandpass filter implementation
   - Root Mean Square (RMS) calculation for Kinematic Stress Index
   - IRI proxy derivation from vibration data

4. **LSTM RUL Predictor** (`model-lstm.py`)
   - Two-layer LSTM architecture (128 and 64 units)
   - Dropout regularization (0.3) to prevent overfitting
   - Predicts Remaining Useful Life (RUL) from time-series sensor data

### Libraries & Dependencies

- **numpy** - Numerical computing and array operations
- **pandas** - Data manipulation and analysis
- **scipy** - Signal processing (Butterworth filters, bandpass filtering)
- **scikit-learn** - Machine learning (Random Forest, preprocessing, train/test split)
- **tensorflow/keras** - Deep learning framework for LSTM implementation

### Installation

```bash
pip install numpy pandas scipy scikit-learn tensorflow
```

### Running the Application

Execute each module independently to test different components:

```bash
# Test signal filtering and MKT calculation
python filter.py

# Test static quality prediction
python feature-engineering.py

# Test kinematic stress calculation from accelerometer data
python ks-calculation.py

# View LSTM model architecture
python model-lstm.py
```

### Key Parameters

- **Sensor Sampling Rate**: 50 Hz (configurable in `filter.py` and `ks-calculation.py`)
- **Bandpass Filter Range**: 0.5-20 Hz (isolates road vibration from gravity and noise)
- **Arrhenius Constants**: Ea = 83.14 kJ/mol, R = 8.314 J/mol·K
- **LSTM Architecture**: 128 → 64 units with tanh activation
- **Dropout Rate**: 0.3

