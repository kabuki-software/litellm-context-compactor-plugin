import litellm
from typing import Optional, Dict, Any, List
from compressed_context import compress_with_stats

class CompressedContextPlugin:
    def __init__(self):
        self.level = 'ultra'

    def pre_call(self, model: str, api_key: Optional[str], messages: List[Dict[str, Any]], optional_params: Dict[str, Any], print_verbose: bool, **kwargs) -> tuple:
        if len(messages) < 2 or not messages[0].get('content'):  # Skip if no system or short
            return model, api_key, messages, optional_params, print_verbose, kwargs

        system_content = messages[0]['content']
        stats = compress_with_stats(system_content, self.level)
        messages[0]['content'] = stats['instructions'] + '\\n\\n' + stats['compressed']
        optional_params['compaction_stats'] = stats
        if print_verbose:
            print(f"Compressed system prompt: {stats['reduction_pct']:.1f}% reduction ({stats['original_tokens']} → {stats['net_tokens']} net tokens)")
        return model, api_key, messages, optional_params, print_verbose, kwargs

    def post_call(self, response: Any, **kwargs) -> Any:
        stats = kwargs.get('optional_params', {}).get('compaction_stats')
        if stats:
            response['compaction_stats'] = stats
        return response

# Global instance for --plugins
plugin = CompressedContextPlugin()