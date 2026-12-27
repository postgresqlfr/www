---
title: "O.2. Les rôles par défaut sont renommés en rôles prédéfinis"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="appendixes.html">Annexes</a></span> » <span class="breadcrumb-link"><a href="appendix-obsolete.html">Fonctionnalités obsolètes ou renommées</a></span> » <span class="breadcrumb-node">Les rôles par défaut sont renommés en rôles prédéfinis</span><div class="supported-versions">Supported Versions: <a href="../18/default-roles.html">18</a> / <strong>17</strong> / <a href="../16/default-roles.html">16</a> / <a href="../15/default-roles.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="recovery-config.html" title="O.1. fichier recovery.conf intégré à postgresql.conf">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="appendix-obsolete.html" title="Annexe O. Fonctionnalités obsolètes ou renommées">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="pgxlogdump.html" title="O.3. pg_xlogdump renommé en pg_waldump">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">O.1. fichier <code class="filename">recovery.conf</code> intégré à <code class="filename">postgresql.conf</code> </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 17.11">Sommaire</a></td><td width="40%" align="right" valign="top"> O.3. <code class="command">pg_xlogdump</code> renommé en <code class="command">pg_waldump</code></td></tr></table></div></div>

## O\.2\. Les rôles par défaut sont renommés en rôles prédéfinis { id="DEFAULT-ROLES" }

<div class="pgContent"><a id="id-1.11.16.4.2" class="indexterm"></a><p>
    PostgreSQL 13 et les versions précédentes utilisent le terme <span class="quote">« <span class="quote">rôle
    par défaut</span> »</span>. Cependant, comme ces rôles ne peuvent pas être
    changés et sont installés comme faisant partie du système à
    l'initialisation, le terme le plus approprié à utiliser est <span class="quote">« <span class="quote">rôles
    prédéfinis</span> »</span>. Voir <a class="xref" href="predefined-roles.html" title="21.5. Rôles prédéfinis">Section 21.5</a> pour la
    documentation actuelle à propos des rôles prédéfinis, et les <a class="link" href="release-prior.html" title="E.13. Versions précédentes">notes de version pour PostgreSQL 14</a> pour
    plus de détails sur ce changement.
   </p></div>
