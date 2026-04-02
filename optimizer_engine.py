import os
import yaml
import re
from typing import List, Dict, Any
from markdown_it import MarkdownIt

class TokenOptimizerEngine:
    """
    v2.3 [Stellar Shield] - The Architect's Guardian
    
    Changelog (v2.3):
    - [Array Preservation]: Reverted content prefix regex to r'^[\s>]*' to prevent destroying YAML arrays.
    - [Tilde Immunity]: Added fence type check to prevent false-positive blocking of Tilde (~~~) fences.
    - [Absolute Path Protocol]: Fully compatible with absolute path messaging.
    """
    def __init__(self):
        self.md = MarkdownIt("commonmark", {"breaks": True, "html": True})
        # 核心正则：indent(1), marker(2), backticks(3), tildes(4), trailing(5)
        self.FENCE_PATTERN = re.compile(r'^(\s{0,3})((`{3,})|(~{3,}))(.*)')

    def _prune(self, obj):
        if isinstance(obj, dict):
            pruned = {k: self._prune(v) for k, v in obj.items()}
            return {k: v for k, v in pruned.items() if v not in [None, "", [], {}, "null", "None"]}
        elif isinstance(obj, list):
            pruned = [self._prune(x) for x in obj]
            return [v for v in pruned if v not in [None, "", [], {}, "null", "None"]]
        return obj

    def _optimize_yaml_block(self, content: str) -> str:
        try:
            data = yaml.safe_load(content)
            if not data: return ""
            pruned_data = self._prune(data)
            if not pruned_data: return ""
            return yaml.dump(pruned_data, sort_keys=False, allow_unicode=True, width=1000, default_flow_style=False).strip()
        except Exception:
            return content.strip()

    def _get_max_consecutive_backticks(self, content: str) -> int:
        matches = re.findall(r'`{1,}', content)
        if not matches: return 0
        return max(len(m) for m in matches)

    def apply_padding(self, lines: List[str], target_tokens: int = 1024) -> List[str]:
        padding_line = "&#x200B;" * target_tokens + "\n"
        if lines and lines[0].startswith("&#x200B;"):
            lines[0] = padding_line
        else:
            lines.insert(0, padding_line)
        return lines

    def run_surgery(self, file_path: str):
        if not os.path.exists(file_path):
            print(f"[!] Error: File {file_path} not found.")
            return False

        with open(file_path, 'r', encoding='utf-8') as f:
            raw_lines = f.readlines()
        
        full_text = "".join(raw_lines)
        tokens = self.md.parse(full_text)
        
        targets = []
        for token in tokens:
            if token.type == "fence" and token.info in ["yaml", "yml"]:
                targets.append(token)
        
        targets.sort(key=lambda x: x.map[0] if x.map else 0, reverse=True)
        
        for target in targets:
            if not target.map: continue
            start_line, end_line = target.map[0], target.map[1]
            block_lines = raw_lines[start_line:end_line]
            
            opening_line = block_lines[0]
            closing_line = block_lines[-1]
            
            open_match = self.FENCE_PATTERN.match(opening_line)
            close_match = self.FENCE_PATTERN.match(closing_line)
            
            if not open_match or not close_match:
                continue
                
            fence_marker = open_match.group(2)
            indent_prefix = close_match.group(1)
            
            # --- [Stellar Fix 1]: 严格闭合校验 ---
            if close_match.group(5).strip() != '':
                print(f"[!] Warning: Malformed closing fence at lines {start_line+1}-{end_line}. Skipping.")
                continue

            # --- [Stellar Fix 2]: 限定反引号拦截域 (Tilde Immunity) ---
            # 只有当外层也是反引号时，才存在坍塌风险。波浪线围栏对内部反引号免疫。
            if fence_marker.startswith('`'):
                max_inner_ticks = self._get_max_consecutive_backticks(target.content)
                if len(fence_marker) <= max_inner_ticks:
                    print(f"[!] Danger: Backtick overlap detected. Skipping.")
                    continue
            
            # --- [Stellar Fix 3]: 物理缩进捕获 (Corrected Regex) ---
            # 正确认知：Markdown 列表内部行不继承符号，仅继承空格或引用符。
            # 使用 r'^[\s>]*' 防止将 YAML 数组符号 (-) 误捕获为前缀。
            content_lines = target.content.splitlines()
            prefix = ""
            for i, c_line in enumerate(content_lines):
                if not c_line.strip() or c_line.strip().startswith('#'):
                    continue
                if (i + 1) < len(block_lines):
                    raw_line = block_lines[i + 1]
                    if c_line in raw_line:
                        prefix_match = re.match(r'^[\s>]*', raw_line)
                        prefix = prefix_match.group(0) if prefix_match else ""
                        break
            
            optimized_content = self._optimize_yaml_block(target.content)
            
            if not optimized_content:
                raw_lines[start_line:end_line] = []
            else:
                new_block = [block_lines[0]] 
                for line in optimized_content.splitlines():
                    new_block.append(f"{prefix}{line}\n")
                new_block.append(f"{indent_prefix}{fence_marker}\n")
                raw_lines[start_line:end_line] = new_block

        raw_lines = self.apply_padding(raw_lines)
        tmp_path = file_path + ".tmp"
        with open(tmp_path, 'w', encoding='utf-8') as f:
            f.writelines(raw_lines)
        os.replace(tmp_path, file_path)
        return True

if __name__ == "__main__":
    import sys
    if len(sys.argv) > 1:
        target_file = sys.argv[1]
        if os.path.exists(target_file):
            engine = TokenOptimizerEngine()
            print(f"[v2.3 Stellar Shield] Processing: {target_file}")
            engine.run_surgery(target_file)
            print("[OK] Optimization complete.")
