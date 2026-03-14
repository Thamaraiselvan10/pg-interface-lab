/*
 * USE CASE: Native C Interaction with PostgreSQL.
 * TASK: Learning how to manage database sockets and connections using libpq.
 */

#include <stdio.h>
#include <stdlib.h>
#include <libpq-fe.h>

int main() {
    // Connection string - Adjust for your local PostgreSQL 18.3 installation
    const char *conninfo = "host=localhost port=5432 dbname=postgres user=postgres password=your_password_here";
    PGconn *conn;
    PGresult *res;

    // Establishing connection via Sockets
    conn = PQconnectdb(conninfo);

    if (PQstatus(conn) != CONNECTION_OK) {
        fprintf(stderr, "Connection failed: %s", PQerrorMessage(conn));
        PQfinish(conn);
        return 1;
    }

    printf("[+] Successfully connected to PostgreSQL using C API.\n");

    // Fetching data to verify interaction
    res = PQexec(conn, "SELECT name, department FROM employees LIMIT 5");

    if (PQresultStatus(res) != PGRES_TUPLES_OK) {
        fprintf(stderr, "Query failed: %s", PQerrorMessage(conn));
        PQclear(res);
        PQfinish(conn);
        return 1;
    }

    // Iterating through results
    int rows = PQntuples(res);
    for (int i = 0; i < rows; i++) {
        printf("Employee: %s | Dept: %s\n", PQgetvalue(res, i, 0), PQgetvalue(res, i, 1));
    }

    PQclear(res);
    PQfinish(conn);
    return 0;
}