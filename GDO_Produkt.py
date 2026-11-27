from gdo.base.GDO import GDO
from gdo.core.GDT_AutoInc import GDT_AutoInc
from gdo.core.GDT_Name import GDT_Name


class GDO_Project(GDO):
    def gdo_columns(self):
        return [
            GDT_AutoInc('pr_id'),
            GDT_Name('pr_name'),
        ]