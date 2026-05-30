"""Paquete raíz del proyecto SmartMatch."""

try:
    import pymysql

    pymysql.install_as_MySQLdb()
except ImportError:
    pass