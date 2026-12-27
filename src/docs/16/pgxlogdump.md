---
title: "O.3. pg_xlogdump renommé en pg_waldump"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="appendixes.html">Annexes</a></span> » <span class="breadcrumb-link"><a href="appendix-obsolete.html">Fonctionnalités obsolètes ou renommées</a></span> » <span class="breadcrumb-node"><code class="command">pg_xlogdump</code> renommé en <code class="command">pg_waldump</code></span><div class="supported-versions">Supported Versions: <a href="../18/pgxlogdump.html">18</a> / <a href="../17/pgxlogdump.html">17</a> / <strong>16</strong> / <a href="../15/pgxlogdump.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="default-roles.html" title="O.2. Les rôles par défaut sont renommés en rôles prédéfinis">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="appendix-obsolete.html" title="Annexe O. Fonctionnalités obsolètes ou renommées">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="app-pgresetxlog.html" title="O.4. pg_resetxlog renommé en pg_resetwal">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">O.2. Les rôles par défaut sont renommés en rôles prédéfinis </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> O.4. <code class="command">pg_resetxlog</code> renommé en <code class="command">pg_resetwal</code></td></tr></table></div></div>

## O\.3\. <code class="command">pg\_xlogdump</code> renommé en <code class="command">pg\_waldump</code> { id="PGXLOGDUMP" }

<div class="pgContent"><a id="id-1.11.16.5.2" class="indexterm"></a><p>
    PostgreSQL 9.6 et les versions antérieures fournissaient une commande
    nommée <code class="command">pg_xlogdump</code>
    <a id="id-1.11.16.5.3.2" class="indexterm"></a> pour lire les
    fichiers des journaux de transactions (WAL). Cette commande a été renommée
    en <code class="command">pg_waldump</code>, voir <a class="xref" href="pgwaldump.html" title="pg_waldump"><span class="refentrytitle"><span class="application">pg_waldump</span></span></a>
    pour la documentation de <code class="command">pg_resetwal</code> et voir les <a class="link" href="release-prior.html" title="E.17. Versions précédentes">notes de version de PostgreSQL 10</a> pour les
    détails sur ce changement.
   </p></div>
