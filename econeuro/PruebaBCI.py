from brainflow.board_shim import BoardShim, BrainFlowInputParams, BoardIds
import time
board_id = BoardIds.SYNTHETIC_BOARD.value
board = BoardShim(board_id, BrainFlowInputParams())
board.prepare_session()
try:
    board.start_stream()
    time.sleep(5)
    datos = board.get_board_data()
    print("Canales EEG:", BoardShim.get_eeg_channels(board_id))
    print("Frecuencia:", BoardShim.get_sampling_rate(board_id), "Hz")
    print("Datos recibidos:", datos.shape)
    assert datos.shape[1] > 0
    print("PRUEBA DE SIMULACION COMPLETADA")
finally:
    if board.is_prepared():
        board.release_session()
print("RECURSOS LIBERADOS")
