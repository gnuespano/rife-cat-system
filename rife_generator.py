import numpy as np
from scipy import signal
import io
from scipy.io import wavfile

class RifeFrequencyGenerator:
    """
    🍟♤ CAT RIFE SYSTEM - SUPREME EDITION 🐟🎁
    Gerador de Frequências Rife (Servidor)
    """
    
    def __init__(self, sample_rate=44100, amplitude=0.8):
        self.sample_rate = sample_rate
        self.amplitude = min(amplitude, 1.0)
        
        self.rife_database = {
            "GERAL": {
                "regeneracao": [2720, 2489, 2008, 880, 787, 727, 465, 444],
                "inflamacao": [1550, 880, 832, 787, 727, 465, 440, 428],
                "dor": [3040, 1550, 880, 832, 787, 727, 666, 440],
                "imunidade": [2489, 2008, 1550, 880, 802, 787, 727, 465],
                "detox": [1550, 880, 832, 802, 787, 727, 444, 304],
                "energia": [2008, 999, 880, 787, 727, 528, 465, 432],
                "sono": [396, 285, 174, 111, 90, 63, 33, 7.83],
                "foco": [2008, 1550, 1440, 1000, 880, 802, 727, 440]
            },
            "PATOGENOS": {
                "bacterias_gram_pos": [1550, 880, 832, 800, 787, 776, 727, 465],
                "bacterias_gram_neg": [1550, 880, 832, 802, 787, 776, 727, 690],
                "virus_envelopados": [2489, 2008, 1550, 880, 802, 787, 727, 522],
                "virus_nao_envelopados": [2489, 2008, 1550, 880, 802, 787, 727, 465],
                "fungos": [1550, 880, 832, 802, 787, 776, 727, 465],
                "parasitas": [3040, 2489, 2008, 1550, 880, 802, 787, 727]
            },
            "ORGAOS": {
                "figado": [1550, 880, 802, 787, 727, 465, 440, 304],
                "rins": [1550, 880, 832, 802, 787, 727, 465, 444],
                "pulmoes": [1550, 880, 832, 802, 787, 727, 465, 440],
                "coracao": [2008, 1550, 880, 787, 727, 465, 440, 396],
                "cerebro": [2008, 1550, 1000, 880, 802, 787, 727, 528],
                "intestino": [1550, 880, 832, 802, 787, 727, 465, 444],
                "pele": [1550, 880, 832, 802, 787, 727, 660, 570]
            },
            "EMOCIONAL": {
                "ansiedade": [396, 285, 174, 111, 528, 432, 417, 639],
                "depressao": [396, 528, 741, 852, 963, 432, 639, 174],
                "medo": [396, 417, 528, 639, 741, 852, 963, 285],
                "raiva": [174, 285, 396, 417, 528, 639, 741, 852],
                "tristeza": [396, 528, 639, 741, 852, 963, 432, 285],
                "estresse": [396, 285, 174, 111, 528, 432, 639, 852]
            },
            "FREQUENCIAS_SOLFEJO": {
                "396_libertacao": [396],
                "417_transformacao": [417],
                "528_amor": [528],
                "639_conexao": [639],
                "741_despertar": [741],
                "852_intuicao": [852],
                "963_divino": [963],
                "432_universal": [432]
            }
        }
    
    def generate_waveform(self, frequency, duration, wave_type="sine", duty_cycle=0.5):
        t = np.linspace(0, duration, int(self.sample_rate * duration), endpoint=False)
        if wave_type == "sine":
            wave = np.sin(2 * np.pi * frequency * t)
        elif wave_type == "square":
            wave = signal.square(2 * np.pi * frequency * t, duty=duty_cycle)
        elif wave_type == "sawtooth":
            wave = signal.sawtooth(2 * np.pi * frequency * t)
        elif wave_type == "triangle":
            wave = signal.sawtooth(2 * np.pi * frequency * t, width=0.5)
        else:
            wave = np.sin(2 * np.pi * frequency * t)
        return wave * self.amplitude
    
    def export_wav(self, frequencies, duration_per_freq=60, wave_type="sine"):
        all_audio = np.array([])
        for freq in frequencies:
            audio = self.generate_waveform(freq, duration_per_freq, wave_type)
            all_audio = np.concatenate([all_audio, audio, np.zeros(int(self.sample_rate * 1.0))])
        audio_16bit = np.int16(all_audio * 32767)
        buf = io.BytesIO()
        wavfile.write(buf, self.sample_rate, audio_16bit)
        buf.seek(0)
        return buf