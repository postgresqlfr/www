---
title: "O.5. pg_receivexlog renommé en pg_receivewal"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="appendixes.html">Annexes</a></span> » <span class="breadcrumb-link"><a href="appendix-obsolete.html">Fonctionnalités obsolètes ou renommées</a></span> » <span class="breadcrumb-node"><code class="command">pg_receivexlog</code> renommé en <code class="command">pg_receivewal</code></span><div class="supported-versions">Supported Versions: <a href="../18/app-pgreceivexlog.html">18</a> / <strong>17</strong> / <a href="../16/app-pgreceivexlog.html">16</a> / <a href="../15/app-pgreceivexlog.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="app-pgresetxlog.html" title="O.4. pg_resetxlog renommé en pg_resetwal">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="appendix-obsolete.html" title="Annexe O. Fonctionnalités obsolètes ou renommées">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="frenchtranslation.html" title="Annexe P. Traduction française">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">O.4. <code class="command">pg_resetxlog</code> renommé en <code class="command">pg_resetwal</code> </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 17.11">Sommaire</a></td><td width="40%" align="right" valign="top"> Annexe P. Traduction française</td></tr></table></div></div>

## O\.5\. <code class="command">pg\_receivexlog</code> renommé en <code class="command">pg\_receivewal</code> { id="APP-PGRECEIVEXLOG" }

<div class="pgContent"><a id="id-1.11.16.7.2" class="indexterm"></a><p>
    PostgreSQL 9.6 et les versions antérieures fournissaient une commande
    nommée <code class="command">pg_receivexlog</code>
    <a id="id-1.11.16.7.3.2" class="indexterm"></a> pour récupérer
    les fichiers des journaux de transactions (WAL). Cette commande a été
    renommée en <code class="command">pg_receivewal</code>, voir <a class="xref" href="app-pgreceivewal.html" title="pg_receivewal"><span class="refentrytitle"><span class="application">pg_receivewal</span></span></a> pour la documentation de
    <code class="command">pg_receivewal</code> et voir les <a class="link" href="release-prior.html" title="E.13. Versions précédentes">notes de version de PostgreSQL 10</a> pour les
    détails sur ce changement.
   </p></div>
