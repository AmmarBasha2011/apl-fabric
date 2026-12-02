"""مولّد تلقائياً — مكتبة fabric لـ APL.

تنفيذ أوامر عن بعد عبر SSH.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية fabric، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FABRIC_FUNCS = {
    "فابريك_إعداد_إعداد": "fabric.config.Config",
    "فابريك_إعداد_إعداد_جلوبال_ديفاولتس": "fabric.config.Config.global_defaults",
    "فابريك_إعداد_إعداد_حمّل_سش_إعداد": "fabric.config.Config.load_ssh_config",
    "فابريك_إعداد_إعداد_ضبط_رونتيم_سش_مسار": "fabric.config.Config.set_runtime_ssh_path",
    "فابريك_إعداد_إعداد_فروم_ف_1": "fabric.config.Config.from_v1",
    "فابريك_إعداد_إعداد_كلون": "fabric.config.Config.clone",
    "فابريك_اوث_افتح_SSH_اوث_ستراتيجي": "fabric.auth.OpenSSHAuthStrategy",
    "فابريك_اوث_افتح_SSH_اوث_ستراتيجي_أغلق": "fabric.auth.OpenSSHAuthStrategy.close",
    "فابريك_اوث_افتح_SSH_اوث_ستراتيجي_اوثينتيكات": "fabric.auth.OpenSSHAuthStrategy.authenticate",
    "فابريك_اوث_افتح_SSH_اوث_ستراتيجي_جلب_بوبكيس": "fabric.auth.OpenSSHAuthStrategy.get_pubkeys",
    "فابريك_اوث_افتح_SSH_اوث_ستراتيجي_جلب_ساورسيس": "fabric.auth.OpenSSHAuthStrategy.get_sources",
    "فابريك_تاسكس_تاسك": "fabric.tasks.Task",
    "فابريك_تاسكس_تاسك_2": "fabric.tasks.task",
    "فابريك_تاسكس_كونيكتيون_استدعاء": "fabric.tasks.ConnectionCall",
    "فابريك_تاسكس_كونيكتيون_استدعاء_كلون_كوارجس": "fabric.tasks.ConnectionCall.clone_kwargs",
    "فابريك_تاسكس_كونيكتيون_استدعاء_ماك_كونتيكست": "fabric.tasks.ConnectionCall.make_context",
    "فابريك_ترانسفير_ترانسفير": "fabric.transfer.Transfer",
    "فابريك_ترانسفير_ترانسفير_بوت": "fabric.transfer.Transfer.put",
    "فابريك_ترانسفير_ترانسفير_جلب": "fabric.transfer.Transfer.get",
    "فابريك_ترانسفير_ترانسفير_يس_ريموت_دير": "fabric.transfer.Transfer.is_remote_dir",
    "فابريك_ترانسفير_نتيجة": "fabric.transfer.Result",
    "فابريك_تونيلس_تونيل": "fabric.tunnels.Tunnel",
    "فابريك_تونيلس_تونيل_اقرأ_اند_اكتب": "fabric.tunnels.Tunnel.read_and_write",
    "فابريك_تونيلس_تونيل_ماناجير": "fabric.tunnels.TunnelManager",
    "فابريك_جمّع_ثريد_وركير": "fabric.group.thread_worker",
    "فابريك_جمّع_ثريدينج_جمّع": "fabric.group.ThreadingGroup",
    "فابريك_جمّع_جمّع": "fabric.group.Group",
    "فابريك_جمّع_جمّع_أغلق": "fabric.group.Group.close",
    "فابريك_جمّع_جمّع_بوت": "fabric.group.Group.put",
    "فابريك_جمّع_جمّع_جلب": "fabric.group.Group.get",
    "فابريك_جمّع_جمّع_سودو": "fabric.group.Group.sudo",
    "فابريك_جمّع_جمّع_شغّل": "fabric.group.Group.run",
    "فابريك_جمّع_جمّع_فروم_كونيكتيونس": "fabric.group.Group.from_connections",
    "فابريك_جمّع_جمّع_نتيجة": "fabric.group.GroupResult",
    "فابريك_جمّع_سيريال_جمّع": "fabric.group.SerialGroup",
    "فابريك_رونيرس_ريموت": "fabric.runners.Remote",
    "فابريك_رونيرس_ريموت_أغلق_بروك_ستدين": "fabric.runners.Remote.close_proc_stdin",
    "فابريك_رونيرس_ريموت_إيقاف": "fabric.runners.Remote.stop",
    "فابريك_رونيرس_ريموت_اقرأ_بروك_ستداوت": "fabric.runners.Remote.read_proc_stdout",
    "فابريك_رونيرس_ريموت_اقرأ_بروك_ستدير": "fabric.runners.Remote.read_proc_stderr",
    "فابريك_رونيرس_ريموت_بدء": "fabric.runners.Remote.start",
    "فابريك_رونيرس_ريموت_جينيرات_نتيجة": "fabric.runners.Remote.generate_result",
    "فابريك_رونيرس_ريموت_ريتورنكود": "fabric.runners.Remote.returncode",
    "فابريك_رونيرس_ريموت_سيند_بدء_ميساج": "fabric.runners.Remote.send_start_message",
    "فابريك_رونيرس_ريموت_سيند_ينتيروبت": "fabric.runners.Remote.send_interrupt",
    "فابريك_رونيرس_ريموت_شغّل": "fabric.runners.Remote.run",
    "فابريك_رونيرس_ريموت_شيل": "fabric.runners.RemoteShell",
    "فابريك_رونيرس_ريموت_شيل_سيند_بدء_ميساج": "fabric.runners.RemoteShell.send_start_message",
    "فابريك_رونيرس_ريموت_كيل": "fabric.runners.Remote.kill",
    "فابريك_رونيرس_ريموت_هاندل_نافذة_تشانج": "fabric.runners.Remote.handle_window_change",
    "فابريك_رونيرس_كاريس_اباوت_سيجوينتش": "fabric.runners.cares_about_SIGWINCH",
    "فابريك_رونيرس_نتيجة": "fabric.runners.Result",
    "فابريك_كونيكتيون_ديريف_شورثاند": "fabric.connection.derive_shorthand",
    "فابريك_كونيكتيون_كونيكتيون": "fabric.connection.Connection",
    "فابريك_كونيكتيون_كونيكتيون_أغلق": "fabric.connection.Connection.close",
    "فابريك_كونيكتيون_كونيكتيون_إنشاء_سيسيون": "fabric.connection.Connection.create_session",
    "فابريك_كونيكتيون_كونيكتيون_افتح": "fabric.connection.Connection.open",
    "فابريك_كونيكتيون_كونيكتيون_افتح_جاتيوي": "fabric.connection.Connection.open_gateway",
    "فابريك_كونيكتيون_كونيكتيون_بوت": "fabric.connection.Connection.put",
    "فابريك_كونيكتيون_كونيكتيون_جلب": "fabric.connection.Connection.get",
    "فابريك_كونيكتيون_كونيكتيون_جلب_جاتيوي": "fabric.connection.Connection.get_gateway",
    "فابريك_كونيكتيون_كونيكتيون_ديريف_شورثاند": "fabric.connection.Connection.derive_shorthand",
    "فابريك_كونيكتيون_كونيكتيون_ريسولف_كونيكت_كوارجس": "fabric.connection.Connection.resolve_connect_kwargs",
    "فابريك_كونيكتيون_كونيكتيون_سفتب": "fabric.connection.Connection.sftp",
    "فابريك_كونيكتيون_كونيكتيون_سودو": "fabric.connection.Connection.sudo",
    "فابريك_كونيكتيون_كونيكتيون_شغّل": "fabric.connection.Connection.run",
    "فابريك_كونيكتيون_كونيكتيون_شيل": "fabric.connection.Connection.shell",
    "فابريك_كونيكتيون_كونيكتيون_فروم_ف_1": "fabric.connection.Connection.from_v1",
    "فابريك_كونيكتيون_كونيكتيون_فوروارد_ريموت": "fabric.connection.Connection.forward_remote",
    "فابريك_كونيكتيون_كونيكتيون_فوروارد_لوكال": "fabric.connection.Connection.forward_local",
    "فابريك_كونيكتيون_كونيكتيون_لوكال": "fabric.connection.Connection.local",
    "فابريك_مين_فاب": "fabric.main.Fab",
    "فابريك_مين_فاب_إنشاء_إعداد": "fabric.main.Fab.create_config",
    "فابريك_مين_فاب_بارس_كور": "fabric.main.Fab.parse_core",
    "فابريك_مين_فاب_برينت_فيرسيون": "fabric.main.Fab.print_version",
    "فابريك_مين_فاب_حدّث_إعداد": "fabric.main.Fab.update_config",
    "فابريك_مين_فاب_حمّل_كوليكتيون": "fabric.main.Fab.load_collection",
    "فابريك_مين_فاب_كور_ارجس": "fabric.main.Fab.core_args",
    "فابريك_مين_فاب_نو_تاسكس_جيفين": "fabric.main.Fab.no_tasks_given",
    "فابريك_مين_ماك_بروجرام": "fabric.main.make_program",
    "فابريك_وتيل_جلب_لوكال_وسير": "fabric.util.get_local_user",
    "فابريك_يكسيبتيونس_جمّع_استثناء": "fabric.exceptions.GroupException",
    "فابريك_يكسيبتيونس_نوثينج_إلى_دو": "fabric.exceptions.NothingToDo",
    "فابريك_يكسيبتيونس_ينفاليد_V_1_ينف": "fabric.exceptions.InvalidV1Env",
    "فابريك_يكسيكوتور_يكسيكوتور": "fabric.executor.Executor",
    "فابريك_يكسيكوتور_يكسيكوتور_باراميتيريز": "fabric.executor.Executor.parameterize",
    "فابريك_يكسيكوتور_يكسيكوتور_ديدوب": "fabric.executor.Executor.dedupe",
    "فابريك_يكسيكوتور_يكسيكوتور_نورماليز_هوستس": "fabric.executor.Executor.normalize_hosts",
    "فابريك_يكسيكوتور_يكسيكوتور_يكسباند_كالس": "fabric.executor.Executor.expand_calls",
}

FABRIC_CONSTS = {
}

IMPORT_MODULES = ['fabric', 'fabric.auth', 'fabric.config', 'fabric.connection', 'fabric.exceptions', 'fabric.executor', 'fabric.group', 'fabric.main', 'fabric.runners', 'fabric.tasks', 'fabric.transfer', 'fabric.tunnels', 'fabric.util']
IMPORT_CHECK = r"(?<![\w.])(?:fabric)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FABRIC_HELP = [
    "# fabric - تنفيذ أوامر عن بعد عبر SSH",
]

_FABRIC_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _fabric_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FABRIC_CONSTS:
        return FABRIC_CONSTS[word]
    if word in FABRIC_FUNCS:
        return FABRIC_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FABRIC_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FABRIC_TOKEN.sub(_fabric_replace, text)
