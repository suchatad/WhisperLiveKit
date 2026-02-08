# %%
# Simple audio player
# Run in Jupyter notebook or VSCode

# %%
from IPython.display import Audio
import numpy as np

incoming_audio = open("incoming_audio", "rb")
bytes = incoming_audio.read()
Audio(np.frombuffer(bytes, dtype=np.float32), rate=16000, autoplay=True)
# %%
