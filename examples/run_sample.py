from log_core_extractor import LogCoreExtractor

if __name__ == "__main__":
    agent = LogCoreExtractor()
    for result in agent.extract_many([
        "CHK_STATE :: node_04 -> sync_gap?!",
        "PRUNE_CTX :: drop[old_hist, dup_tag] => keep(core_goal)",
        "FB_PATH :: primary_timeout -> safe_cache [warn]",
    ]):
        print(result.model_dump_json())
