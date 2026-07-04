from src.model import CrystallineNet
import numpy as np
c = CrystallineNet()
print('Phonon wave:', c.phonon_propagate(np.array([1, 0, -1, 0])))