from log_checker import count_errors

def test_count_each_group(tmp_path):
    log = tmp_path/"game.log"
    log.write_text(
        "[INFO] started\n"
        "[WARN] low memory\n"
        "[ERROR] missing texture\n"
        "[ERROR] missing mesh\n"
        "[CRASH] access violation\n", encoding="utf-8")
    result = count_errors(log)
    assert result["ERROR"] == 2
    assert result["WARN"] == 1
    assert result["CRASH"] == 1
    
def test_log_without_errors_counts_nothing(tmp_path):
    log = tmp_path/"game.log"
    log.write_text("[INFO] started\n", encoding="utf-8")
    result = count_errors(log)
    assert sum(result.values()) == 0