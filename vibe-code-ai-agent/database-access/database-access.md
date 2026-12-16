# Prepare access to your Autonomous AI Database

## Introduction

Create a dedicated least-privilege connection and verify it before adding AI tooling. You create the restricted lab user when you have authorized administrative access, then configure the default wallet-free TLS connection. Optional Task 4 provides the wallet-based mTLS alternative for databases that require it.

Estimated Time: 25 minutes, excluding access approvals and network changes.

### Objectives

* Scope the workshop to approved tables or views.
* Create a restricted lab user and verify the client-to-database route.
* Configure wallet-free TLS, the default workshop path.
* Use the optional mTLS alternative only when required by your database or organization.
* Save a SQLcl connection for noninteractive MCP use.

### Prerequisites

An existing database, approval for metadata and result sharing, and access to its connection details. To create the lab user yourself, you also need an authorized ADMIN session or delegated user-management privileges and authority to grant the required access. OCI tenancy permissions alone do not grant these database privileges. If you lack them, have your database administrator complete only the provisioning steps below.

## Task 1: Create the restricted lab user

1. Select the development/UAT tables or reporting views needed for your application and confirm which metadata and aggregate outputs may be shared. Do not connect the workshop to production tables. If this is your only dataset, create a separate development/UAT copy first, retain the original and use only the copy throughout the workshop. Prefer masked reporting views without personal data. The database user will be `LAB_READER`; `lab_reader` will be the local SQLcl saved-connection name.

2. Open a SQL worksheet in Database Actions using your authorized ADMIN account, or use an existing authorized administrative connection in SQLcl or SQL Developer. If you are setting up SQLcl for the first time, obtain the connection details in Task 2 first; connect as ADMIN only for provisioning, without saving that administrative connection for MCP.

    ![SQL Web Developer](images/sql-developer.png)

    Create the user directly with SQL. Replace the password placeholder locally with a unique password that meets your database's password policy; retain the double quotes. Do not run the placeholder unchanged. Execute this yourself in the administrative SQL session, outside Codex:

    ```sql
    create user LAB_READER identified by "REPLACE_WITH_YOUR_OWN_PASSWORD";
    ```

    ![Create User](images/create-user.png)

    Keep the real password out of saved scripts, source control, chat and screenshots, and follow your organization's SQL-client history and logging policy. If `LAB_READER` already exists, verify its intended use and privileges rather than dropping it or resetting its password. See [Oracle's SQL user-creation instructions](https://docs.oracle.com/en-us/iaas/autonomous-database-serverless/doc/manage-users-create.html). If you lack the required privileges, have an authorized administrator perform this step.

3. Grant `CREATE SESSION` and direct `SELECT` access only to the approved objects. Run the following pattern in the authorized SQL session, substituting the actual owner and object. The object owner or another account authorized to grant that object's access may need to issue the object grant:

    ```sql
    grant create session to LAB_READER;
    grant select on APPROVED_OWNER.APPROVED_REPORTING_VIEW to LAB_READER;
    ```

    Do not grant broad roles such as `DBA` or `DWROLE`, `SELECT ANY TABLE`, object-creation privileges or write access. This reporting account needs no object-creation quota. Review inherited roles and PUBLIC privileges as well. A SELECT can invoke functions, so review the report SQL even for a restricted account. Use a second similarly restricted account for the app when available.

4. Close the administrative session when provisioning is complete. Use only the restricted account for the remaining labs. Do not save ADMIN credentials in the SQLcl connection store used by MCP or provide them to Codex or the generated app.

    ![Approved scope, restricted user, TLS or mTLS connection and saved SQLcl verification](images/access-scope.svg)

    ![Grant Select](images/grant-select.png)

## Task 2: Get the wallet-free TLS connection details

Wallet-free TLS is the default path for this workshop. Complete this task and Task 3. If your database or organization requires mTLS, use optional Task 4 instead of this task and Task 3, Step 1, then return to Task 3, Step 2 for the shared verification checks.

1. In the OCI Console, open your Autonomous AI Database and its **Database connection** page. Select **TLS** in the connection-string selector. This route requires TLS to be permitted by the database's approved configuration. If TLS is unavailable, use optional Task 4 or have the database administrator review an approved configuration change using [Oracle's TLS settings guide](https://docs.oracle.com/en-us/iaas/autonomous-database-serverless/doc/support-tls-mtls-authentication.html).

    ![Database Connection](images/database-connection.png)

2. Copy the full TLS descriptor for an approved service, such as the low service. Keep its TCPS protocol, host, port, service name and certificate-verification settings unchanged. TLS still encrypts the connection and requires authentication; no wallet download or wallet password is needed. See [Oracle's connection guidance](https://docs.oracle.com/en-us/iaas/autonomous-database-serverless/doc/connect-introduction.html).

    ![TNS Low](images/connection-low.png)

3. Verify the network route. For wallet-free TLS on a public endpoint, the ACL must allow your approved client egress address; use the approved private route for a private endpoint. Obtain any necessary network changes through the authorized administrator. Keep network restrictions and certificate validation enabled.

    ![Disable mTLS](images/disable-mtls.png)

    Disable the mTLS by enabling the access control list and adding your local client ip to the access list.

4. Record your database username, connection method (`TLS without a wallet`), service, full descriptor and approved owner/object names in private local notes. Use this method for the independent Python connection in Lab 6 as well.

## Task 3: Save and test a SQLcl connection

1. Start SQLcl without connecting.

    On Windows, run 
    ```bash
    sql -thin 'LAB_READER@PASTE_FULL_TLS_CONNECTION_STRING_HERE'
    ```

    On macOS, run the following in Terminal, using your actual SQLcl path if it differs:

    ```bash
    <copy>
    "$HOME/tools/sqlcl/bin/sql" /nolog
    </copy>
    ```

    At the `SQL>` prompt, save the wallet-free TLS connection as `lab_reader`. Replace `PASTE_FULL_TLS_CONNECTION_STRING_HERE` with the complete descriptor copied in Task 2, on a single line. Do not use a wallet-only TNS alias or run `set cloudconfig` for this route.

    ```sql
    <copy>
    connect -save lab_reader -savepwd LAB_READER@PASTE_FULL_TLS_CONNECTION_STRING_HERE
    </copy>
    ```

    Enter the database password at SQLcl's hidden password prompt, never in a shell command or chat. Check `help connect` if the installed release differs. If you followed optional Task 4, your saved connection is already configured; continue with Step 2.

2. Verify the account and service:

    ```sql
    <copy>
    select user as CONNECTED_USER,
            sys_context('USERENV', 'SERVICE_NAME') as SERVICE_NAME
    from dual;
    connmgr list
    exit
    </copy>
    ```

3. Repeat the `/nolog` launch command for your OS from Step 1 to start a fresh SQLcl process, then reconnect by saved name. For the optional mTLS route, do not repeat the wallet setup or `connect -save` commands:

    ```sql
    <copy>
    connect -name lab_reader
    select 1 as CONNECTION_OK from dual;
    exit
    </copy>
    ```

    Success means the connection works in a fresh process without reentering a database password or manually setting cloud configuration. If reconnect fails, verify that the saved entry includes the complete TLS descriptor or, for mTLS, the wallet association. If needed, use SQL Developer for VS Code's connection manager to save the appropriate connection details and password, then repeat this fresh-process test. Do not proceed until it passes. Saved passwords are required for SQLcl MCP's unattended connection, so protect the local connection store.

    ![Connection Success](images/connection-success.png)


## Task 4: Optional — Use mTLS with a wallet

Skip this task if you completed the wallet-free TLS path. Use it when the database requires mutual TLS or your organization requires client certificates. This replaces Task 2 and Task 3, Step 1; the remaining verification checks are shared.

1. On the database's **Database connection** page, select the mTLS connection strings and download an instance wallet. Retain its download password in your password manager. If you lack download authorization, obtain the required permissions from your tenancy administrator.

2. Store the ZIP and extracted contents outside the project, for example `~/adb-wallets/agent-lab` or `C:\Users\YOUR_USER\adb-wallets\agent-lab`, accessible only to your OS user. Do not upload them to Codex or commit them. Record an alias from `tnsnames.ora`, such as `YOUR_DATABASE_low`, and the connection method (`mTLS with a wallet`) in private notes. The wallet download password differs from the database password. Python Thin mode uses the extracted `tnsnames.ora` and `ewallet.pem` files. Verify your approved network route as in Task 2, Step 3.

    ![Download Wallet](images/download-wallet.png)

3. Start SQLcl using the launch command for your OS in Task 3, Step 1. Replace the ZIP path and alias below with your values, then save the restricted connection:

    ```sql
    <copy>
    set cloudconfig /Users/YOUR_USER/adb-wallets/agent-lab/Wallet_YOUR_DATABASE.zip
    connect -save lab_reader -savepwd LAB_READER@YOUR_DATABASE_low
    </copy>
    ```

    On Windows use the actual ZIP path, for example `C:\Users\YOUR_USER\adb-wallets\agent-lab\Wallet_YOUR_DATABASE.zip`. Quote file paths containing spaces according to your installed SQLcl help. Enter the database password only at SQLcl's hidden password prompt.

4. Return to **Task 3, Step 2** to verify the account, service and fresh-process saved reconnect. After those checks pass, continue to Lab 3. Retain the wallet settings for the mTLS runtime connection in Lab 6.

    You may now **proceed to the next lab**.

## Learn More

* [Oracle SQLcl TLS connections without a wallet](https://docs.oracle.com/en-us/iaas/autonomous-database-serverless/doc/connect-sqlcl-tls.html)
* [Create database users](https://docs.oracle.com/en-us/iaas/autonomous-database-serverless/doc/manage-users-create.html)
* [Oracle SQLcl wallet connection procedure](https://docs.oracle.com/en/cloud/paas/autonomous-database/serverless/adbsb/connect-sqlcl.html)
* [SQLcl saved connections for MCP](https://docs.oracle.com/en/database/oracle/sql-developer-vscode/26.3/sqdnx/configuring-database-connections.html)
* [Python Thin mode TLS and mTLS connections](https://python-oracledb.readthedocs.io/en/stable/user_guide/connection_handling.html#connecting-to-oracle-cloud-autonomous-databases)

## Acknowledgements

**Authors**

* **Luke Farley**, Senior Cloud Engineer, ONA Data Platform Dev Experience

**Last Updated By/Date:**

* **Luke Farley**, Senior Cloud Engineer, ONA Data Platform Dev Experience December 2026
