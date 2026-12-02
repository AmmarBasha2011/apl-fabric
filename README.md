# مكتبة fabric للغة APL

تنفيذ أوامر عن بعد عبر SSH. كلمات عربية للغة APL تلف حزمة Python الحقيقية `fabric`.

## التثبيت

```
عمار مكتبة تحميل fabric
```

أو من داخل مشروعك:

```apl
استورد fabric
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `fabric`، فلازم تكون متسطبة:

```
pip install fabric
```

## الكلمات اللي بتضيفها

**89 عنصراً عربياً** (الدوال: 89، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `فابريك_إعداد_إعداد` | `fabric.config.Config` | دالة |
| `فابريك_إعداد_إعداد_جلوبال_ديفاولتس` | `fabric.config.Config.global_defaults` | دالة |
| `فابريك_إعداد_إعداد_حمّل_سش_إعداد` | `fabric.config.Config.load_ssh_config` | دالة |
| `فابريك_إعداد_إعداد_ضبط_رونتيم_سش_مسار` | `fabric.config.Config.set_runtime_ssh_path` | دالة |
| `فابريك_إعداد_إعداد_فروم_ف_1` | `fabric.config.Config.from_v1` | دالة |
| `فابريك_إعداد_إعداد_كلون` | `fabric.config.Config.clone` | دالة |
| `فابريك_اوث_افتح_SSH_اوث_ستراتيجي` | `fabric.auth.OpenSSHAuthStrategy` | دالة |
| `فابريك_اوث_افتح_SSH_اوث_ستراتيجي_أغلق` | `fabric.auth.OpenSSHAuthStrategy.close` | دالة |
| `فابريك_اوث_افتح_SSH_اوث_ستراتيجي_اوثينتيكات` | `fabric.auth.OpenSSHAuthStrategy.authenticate` | دالة |
| `فابريك_اوث_افتح_SSH_اوث_ستراتيجي_جلب_بوبكيس` | `fabric.auth.OpenSSHAuthStrategy.get_pubkeys` | دالة |
| `فابريك_اوث_افتح_SSH_اوث_ستراتيجي_جلب_ساورسيس` | `fabric.auth.OpenSSHAuthStrategy.get_sources` | دالة |
| `فابريك_تاسكس_تاسك` | `fabric.tasks.Task` | دالة |
| `فابريك_تاسكس_تاسك_2` | `fabric.tasks.task` | دالة |
| `فابريك_تاسكس_كونيكتيون_استدعاء` | `fabric.tasks.ConnectionCall` | دالة |
| `فابريك_تاسكس_كونيكتيون_استدعاء_كلون_كوارجس` | `fabric.tasks.ConnectionCall.clone_kwargs` | دالة |
| `فابريك_تاسكس_كونيكتيون_استدعاء_ماك_كونتيكست` | `fabric.tasks.ConnectionCall.make_context` | دالة |
| `فابريك_ترانسفير_ترانسفير` | `fabric.transfer.Transfer` | دالة |
| `فابريك_ترانسفير_ترانسفير_بوت` | `fabric.transfer.Transfer.put` | دالة |
| `فابريك_ترانسفير_ترانسفير_جلب` | `fabric.transfer.Transfer.get` | دالة |
| `فابريك_ترانسفير_ترانسفير_يس_ريموت_دير` | `fabric.transfer.Transfer.is_remote_dir` | دالة |
| `فابريك_ترانسفير_نتيجة` | `fabric.transfer.Result` | دالة |
| `فابريك_تونيلس_تونيل` | `fabric.tunnels.Tunnel` | دالة |
| `فابريك_تونيلس_تونيل_اقرأ_اند_اكتب` | `fabric.tunnels.Tunnel.read_and_write` | دالة |
| `فابريك_تونيلس_تونيل_ماناجير` | `fabric.tunnels.TunnelManager` | دالة |
| `فابريك_جمّع_ثريد_وركير` | `fabric.group.thread_worker` | دالة |
| `فابريك_جمّع_ثريدينج_جمّع` | `fabric.group.ThreadingGroup` | دالة |
| `فابريك_جمّع_جمّع` | `fabric.group.Group` | دالة |
| `فابريك_جمّع_جمّع_أغلق` | `fabric.group.Group.close` | دالة |
| `فابريك_جمّع_جمّع_بوت` | `fabric.group.Group.put` | دالة |
| `فابريك_جمّع_جمّع_جلب` | `fabric.group.Group.get` | دالة |
| `فابريك_جمّع_جمّع_سودو` | `fabric.group.Group.sudo` | دالة |
| `فابريك_جمّع_جمّع_شغّل` | `fabric.group.Group.run` | دالة |
| `فابريك_جمّع_جمّع_فروم_كونيكتيونس` | `fabric.group.Group.from_connections` | دالة |
| `فابريك_جمّع_جمّع_نتيجة` | `fabric.group.GroupResult` | دالة |
| `فابريك_جمّع_سيريال_جمّع` | `fabric.group.SerialGroup` | دالة |
| `فابريك_رونيرس_ريموت` | `fabric.runners.Remote` | دالة |
| `فابريك_رونيرس_ريموت_أغلق_بروك_ستدين` | `fabric.runners.Remote.close_proc_stdin` | دالة |
| `فابريك_رونيرس_ريموت_إيقاف` | `fabric.runners.Remote.stop` | دالة |
| `فابريك_رونيرس_ريموت_اقرأ_بروك_ستداوت` | `fabric.runners.Remote.read_proc_stdout` | دالة |
| `فابريك_رونيرس_ريموت_اقرأ_بروك_ستدير` | `fabric.runners.Remote.read_proc_stderr` | دالة |
| `فابريك_رونيرس_ريموت_بدء` | `fabric.runners.Remote.start` | دالة |
| `فابريك_رونيرس_ريموت_جينيرات_نتيجة` | `fabric.runners.Remote.generate_result` | دالة |
| `فابريك_رونيرس_ريموت_ريتورنكود` | `fabric.runners.Remote.returncode` | دالة |
| `فابريك_رونيرس_ريموت_سيند_بدء_ميساج` | `fabric.runners.Remote.send_start_message` | دالة |
| `فابريك_رونيرس_ريموت_سيند_ينتيروبت` | `fabric.runners.Remote.send_interrupt` | دالة |
| `فابريك_رونيرس_ريموت_شغّل` | `fabric.runners.Remote.run` | دالة |
| `فابريك_رونيرس_ريموت_شيل` | `fabric.runners.RemoteShell` | دالة |
| `فابريك_رونيرس_ريموت_شيل_سيند_بدء_ميساج` | `fabric.runners.RemoteShell.send_start_message` | دالة |
| `فابريك_رونيرس_ريموت_كيل` | `fabric.runners.Remote.kill` | دالة |
| `فابريك_رونيرس_ريموت_هاندل_نافذة_تشانج` | `fabric.runners.Remote.handle_window_change` | دالة |
| `فابريك_رونيرس_كاريس_اباوت_سيجوينتش` | `fabric.runners.cares_about_SIGWINCH` | دالة |
| `فابريك_رونيرس_نتيجة` | `fabric.runners.Result` | دالة |
| `فابريك_كونيكتيون_ديريف_شورثاند` | `fabric.connection.derive_shorthand` | دالة |
| `فابريك_كونيكتيون_كونيكتيون` | `fabric.connection.Connection` | دالة |
| `فابريك_كونيكتيون_كونيكتيون_أغلق` | `fabric.connection.Connection.close` | دالة |
| `فابريك_كونيكتيون_كونيكتيون_إنشاء_سيسيون` | `fabric.connection.Connection.create_session` | دالة |
| `فابريك_كونيكتيون_كونيكتيون_افتح` | `fabric.connection.Connection.open` | دالة |
| `فابريك_كونيكتيون_كونيكتيون_افتح_جاتيوي` | `fabric.connection.Connection.open_gateway` | دالة |
| `فابريك_كونيكتيون_كونيكتيون_بوت` | `fabric.connection.Connection.put` | دالة |
| `فابريك_كونيكتيون_كونيكتيون_جلب` | `fabric.connection.Connection.get` | دالة |
| `فابريك_كونيكتيون_كونيكتيون_جلب_جاتيوي` | `fabric.connection.Connection.get_gateway` | دالة |
| `فابريك_كونيكتيون_كونيكتيون_ديريف_شورثاند` | `fabric.connection.Connection.derive_shorthand` | دالة |
| `فابريك_كونيكتيون_كونيكتيون_ريسولف_كونيكت_كوارجس` | `fabric.connection.Connection.resolve_connect_kwargs` | دالة |
| `فابريك_كونيكتيون_كونيكتيون_سفتب` | `fabric.connection.Connection.sftp` | دالة |
| `فابريك_كونيكتيون_كونيكتيون_سودو` | `fabric.connection.Connection.sudo` | دالة |
| `فابريك_كونيكتيون_كونيكتيون_شغّل` | `fabric.connection.Connection.run` | دالة |
| `فابريك_كونيكتيون_كونيكتيون_شيل` | `fabric.connection.Connection.shell` | دالة |
| `فابريك_كونيكتيون_كونيكتيون_فروم_ف_1` | `fabric.connection.Connection.from_v1` | دالة |
| `فابريك_كونيكتيون_كونيكتيون_فوروارد_ريموت` | `fabric.connection.Connection.forward_remote` | دالة |
| `فابريك_كونيكتيون_كونيكتيون_فوروارد_لوكال` | `fabric.connection.Connection.forward_local` | دالة |
| `فابريك_كونيكتيون_كونيكتيون_لوكال` | `fabric.connection.Connection.local` | دالة |
| `فابريك_مين_فاب` | `fabric.main.Fab` | دالة |
| `فابريك_مين_فاب_إنشاء_إعداد` | `fabric.main.Fab.create_config` | دالة |
| `فابريك_مين_فاب_بارس_كور` | `fabric.main.Fab.parse_core` | دالة |
| `فابريك_مين_فاب_برينت_فيرسيون` | `fabric.main.Fab.print_version` | دالة |
| `فابريك_مين_فاب_حدّث_إعداد` | `fabric.main.Fab.update_config` | دالة |
| `فابريك_مين_فاب_حمّل_كوليكتيون` | `fabric.main.Fab.load_collection` | دالة |
| `فابريك_مين_فاب_كور_ارجس` | `fabric.main.Fab.core_args` | دالة |
| `فابريك_مين_فاب_نو_تاسكس_جيفين` | `fabric.main.Fab.no_tasks_given` | دالة |
| `فابريك_مين_ماك_بروجرام` | `fabric.main.make_program` | دالة |
| `فابريك_وتيل_جلب_لوكال_وسير` | `fabric.util.get_local_user` | دالة |
| `فابريك_يكسيبتيونس_جمّع_استثناء` | `fabric.exceptions.GroupException` | دالة |
| `فابريك_يكسيبتيونس_نوثينج_إلى_دو` | `fabric.exceptions.NothingToDo` | دالة |
| `فابريك_يكسيبتيونس_ينفاليد_V_1_ينف` | `fabric.exceptions.InvalidV1Env` | دالة |
| `فابريك_يكسيكوتور_يكسيكوتور` | `fabric.executor.Executor` | دالة |
| `فابريك_يكسيكوتور_يكسيكوتور_باراميتيريز` | `fabric.executor.Executor.parameterize` | دالة |
| `فابريك_يكسيكوتور_يكسيكوتور_ديدوب` | `fabric.executor.Executor.dedupe` | دالة |
| `فابريك_يكسيكوتور_يكسيكوتور_نورماليز_هوستس` | `fabric.executor.Executor.normalize_hosts` | دالة |
| `فابريك_يكسيكوتور_يكسيكوتور_يكسباند_كالس` | `fabric.executor.Executor.expand_calls` | دالة |
