# 可选立绘获取映射

pet_portrait.json 不在默认 patches 目录中。仅显式选择时读取，文件缺失、解析失败或证据不完整时使用原始立绘。数据来自 [SeerAPI #22](https://github.com/SeerAPI/seerapi/pull/22) 的 31 个已核对展示 ID（参考 DefaultPackage 20261204160735、PetAnimPackage 20261203212642），不收录 5 个待确认案例。

按 display_id 单次查询，禁止递归。original 要求当前原图的 RGBA 字节 SHA256、图包哈希以及按原始顺序排列的三个模型包哈希全部一致。官方更新后不再匹配的条目需重新复核，确认修复后移除。

- unity：DefaultPackage 的 Assets/Art/Ui/assets/pet/body/{resource_id}.png，12 对互换，可独立使用任一侧。
- h5_fight：https://seerh5.61.com/resource/assets/fightResource/pet/{resource_id}.png，6 条同编号和 15829 → 70。后者仅共享战斗立绘，不改变精灵身份。

消费者自行获取候选原始 PNG，核对 candidate.png_sha256 和解码后的 RGBA 字节 SHA256（pixels_sha256）。任一不符即回退。映射不包含图片或发布工具。
