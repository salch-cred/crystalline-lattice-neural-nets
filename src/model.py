import numpy as np
class CrystallineNet:
    def phonon_propagate(self, wave):
        return np.fft.fft(wave).real