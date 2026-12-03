def table_to_text(rows: list[list], table_title: str = "") -> str:
    """
    将二维表格转换为带字段名称的文本。
    默认第一行是表头。
    """
    if not rows or len(rows) < 2:
        return ""

    headers = [
        str(cell).strip() if cell is not None else ""
        for cell in rows[0]
    ]

    lines = []

    if table_title:
        lines.append(f"表格标题：{table_title}")

    for row_index, row in enumerate(rows[1:], start=1):
        values = [
            str(cell).strip() if cell is not None else ""
            for cell in row
        ]

        pairs = []

        for column_index, header in enumerate(headers):
            if not header:
                continue

            value = values[column_index] if column_index < len(values) else ""

            if value:
                pairs.append(f"{header}：{value}")

        if pairs:
            lines.append(
                f"第 {row_index} 行，" + "；".join(pairs)
            )

    return "\n".join(lines)

if __name__ == "__main__":
    rows = [
        ['模块名称', '主要能力', '典型使用角色', '输出数据'],
        ['商品管理', '新增、编辑、停用 SKU', '商品管理员', '商品档案'],
        ['仓库管理', '维护仓库、库区和库位', '仓库主管', '仓库与库位清单'],
        ['库存作业', '入库、出库、盘点、调整', '仓库操作员', '库存流水'],
        ['预警中心', '安全库存监控与提醒', '运营人员', '预警记录'],
        ['数据报表', '库存汇总、作业统计', '运营经理', '统计报表']
    ]
    print(table_to_text(rows, "产品价格表"))