---
title: "19.18. Options courtes"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="admin.html">Administration du serveur</a></span> » <span class="breadcrumb-link"><a href="runtime-config.html">Configuration du serveur</a></span> » <span class="breadcrumb-node">Options courtes</span><div class="supported-versions">Supported Versions: <a href="../18/runtime-config-short.html">18</a> / <strong>17</strong> / <a href="../16/runtime-config-short.html">16</a> / <a href="../15/runtime-config-short.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="runtime-config-developer.html" title="19.17. Options pour les développeurs">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="runtime-config.html" title="Chapitre 19. Configuration du serveur">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="client-authentication.html" title="Chapitre 20. Authentification du client">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">19.17. Options pour les développeurs </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 17.11">Sommaire</a></td><td width="40%" align="right" valign="top"> Chapitre 20. Authentification du client</td></tr></table></div></div>

## 19\.18\. Options courtes { id="RUNTIME-CONFIG-SHORT" }

<div class="pgContent"><p>
    Pour des raisons pratiques, il existe également des commutateurs en
    ligne de commandes sur une seule lettre pour certains paramètres.
    Ceux-ci sont décrits dans
    le <a class="xref" href="runtime-config-short.html#RUNTIME-CONFIG-SHORT-TABLE" title="Tableau 19.4. Clé d'option courte">Tableau 19.4</a>. Certaines des options existent
    pour des raisons historiques et leur présence en tant qu'option courte
    ne doit pas être vue comme une incitation à son utilisation massive.
   </p><div class="table" id="RUNTIME-CONFIG-SHORT-TABLE"><p class="title"><strong>Tableau 19.4. Clé d'option courte</strong></p><div class="table-contents"><table class="table" summary="Clé d'option courte" border="1"><colgroup><col class="col1" /><col class="col2" /></colgroup><thead><tr><th>Option courte</th><th>Équivalent</th></tr></thead><tbody><tr><td><code class="option">-B <em class="replaceable"><code>x</code></em></code></td><td><code class="literal">shared_buffers = <em class="replaceable"><code>x</code></em></code></td></tr><tr><td><code class="option">-d <em class="replaceable"><code>x</code></em></code></td><td><code class="literal">log_min_messages = DEBUG<em class="replaceable"><code>x</code></em></code></td></tr><tr><td><code class="option">-e</code></td><td><code class="literal">datestyle = euro</code></td></tr><tr><td>
        <code class="option">-fb</code>, <code class="option">-fh</code>, <code class="option">-fi</code>,
        <code class="option">-fm</code>, <code class="option">-fn</code>, <code class="option">-fo</code>,
        <code class="option">-fs</code>, <code class="option">-ft</code>
       </td><td>
        <code class="literal">enable_bitmapscan = off</code>,
        <code class="literal">enable_hashjoin = off</code>,
        <code class="literal">enable_indexscan = off</code>,
        <code class="literal">enable_mergejoin = off</code>,
        <code class="literal">enable_nestloop = off</code>,
        <code class="literal">enable_indexonlyscan = off</code>,
        <code class="literal">enable_seqscan = off</code>,
        <code class="literal">enable_tidscan = off</code>
       </td></tr><tr><td><code class="option">-F</code></td><td><code class="literal">fsync = off</code></td></tr><tr><td><code class="option">-h <em class="replaceable"><code>x</code></em></code></td><td><code class="literal">listen_addresses = <em class="replaceable"><code>x</code></em></code></td></tr><tr><td><code class="option">-i</code></td><td><code class="literal">listen_addresses = '*'</code></td></tr><tr><td><code class="option">-k <em class="replaceable"><code>x</code></em></code></td><td><code class="literal">unix_socket_directories = <em class="replaceable"><code>x</code></em></code></td></tr><tr><td><code class="option">-l</code></td><td><code class="literal">ssl = on</code></td></tr><tr><td><code class="option">-N <em class="replaceable"><code>x</code></em></code></td><td><code class="literal">max_connections = <em class="replaceable"><code>x</code></em></code></td></tr><tr><td><code class="option">-O</code></td><td><code class="literal">allow_system_table_mods = on</code></td></tr><tr><td><code class="option">-p <em class="replaceable"><code>x</code></em></code></td><td><code class="literal">port = <em class="replaceable"><code>x</code></em></code></td></tr><tr><td><code class="option">-P</code></td><td><code class="literal">ignore_system_indexes = on</code></td></tr><tr><td><code class="option">-s</code></td><td><code class="literal">log_statement_stats = on</code></td></tr><tr><td><code class="option">-S <em class="replaceable"><code>x</code></em></code></td><td><code class="literal">work_mem = <em class="replaceable"><code>x</code></em></code></td></tr><tr><td><code class="option">-tpa</code>, <code class="option">-tpl</code>, <code class="option">-te</code></td><td><code class="literal">log_parser_stats = on</code>,
        <code class="literal">log_planner_stats = on</code>,
        <code class="literal">log_executor_stats = on</code></td></tr><tr><td><code class="option">-W <em class="replaceable"><code>x</code></em></code></td><td><code class="literal">post_auth_delay = <em class="replaceable"><code>x</code></em></code></td></tr></tbody></table></div></div><br class="table-break" /></div>
