"""
cad_verifier.py  —  结构施工图合规校验

校验规则:
  - 图层合规 (颜色/线宽/名称)
  - 钢筋画法 (24边形 + SOLID / 禁止 r=0 的退化圆)
  - 保护层厚度 (桩/承台 ≥ 50mm)
  - 弯钩角度 (135°) + 平直段长度 (≥ max(10d, 75mm))
  - 文字样式 (工程汉字: simplex.shx + gbcbig.shx)

TODO: 实现 CADVerifier 类
"""
pass
