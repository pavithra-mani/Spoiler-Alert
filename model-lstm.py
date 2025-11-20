from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import LSTM, Dense, Dropout

def build_lstm_rul_predictor(timesteps, features):
    model = Sequential()
    
    # LSTM Layer 1: Captures sequential dependencies over the input window. 
    model.add(LSTM(units=128, activation='tanh', input_shape=(timesteps, features), return_sequences=True))
    model.add(Dropout(0.3))
    
    # LSTM Layer 2: Further compresses learned sequence features.
    model.add(LSTM(units=64, activation='tanh'))
    model.add(Dropout(0.3))
    
    model.add(Dense(units=1, activation='linear')) 
    model.compile(optimizer='adam', loss='mse', metrics=['mae'])
    return model

