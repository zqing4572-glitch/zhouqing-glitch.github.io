"""
任务 Service — 包含清债逻辑和积分计算
"""

from src.repositories.task_repo import TaskRepository


RESCHEDULE_THRESHOLD = 3
COMPLETE_POINTS = {
    "required": 50,
    "optional": 20,
    "fallback": 5,
}


class TaskService:
    """任务业务逻辑"""

    @staticmethod
    def calc_points(task_type: str) -> int:
        """根据任务类型计算完成积分"""
        return COMPLETE_POINTS.get(task_type, 10)

    @staticmethod
    def check_debt_trigger(reschedule_count: int) -> bool:
        """检查是否触发清债模式"""
        return reschedule_count >= RESCHEDULE_THRESHOLD
