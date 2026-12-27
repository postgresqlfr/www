---
title: "38.8. Fonctions en langage de procédures"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 15.19</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-link"><a href="extend.html">Étendre <acronym class="acronym">SQL</acronym></a></span> » <span class="breadcrumb-node">Fonctions en langage de procédures</span><div class="supported-versions">Supported Versions: <a href="../18/xfunc-pl.html">18</a> / <a href="../17/xfunc-pl.html">17</a> / <a href="../16/xfunc-pl.html">16</a> / <strong>15</strong></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="xfunc-volatility.html" title="38.7. Catégories de volatilité des fonctions">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="extend.html" title="Chapitre 38. Étendre SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="xfunc-internal.html" title="38.9. Fonctions internes">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">38.7. Catégories de volatilité des fonctions </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 15.19">Sommaire</a></td><td width="40%" align="right" valign="top"> 38.9. Fonctions internes</td></tr></table></div></div>

## 38\.8\. Fonctions en langage de procédures { id="XFUNC-PL" }

<div class="pgContent"><p>
     <span class="productname">PostgreSQL</span> autorise l'écriture de fonctions
     définies par l'utilisateur dans d'autres langages que SQL et C. Ces autres
     langages sont appelés des <em class="firstterm">langages de procédure</em>
     (<acronym class="acronym">PL</acronym>). Les langages de procédures ne sont pas compilés dans le
     serveur <span class="productname">PostgreSQL</span> ; ils sont fournis comme
     des modules chargeables. Voir le <a class="xref" href="xplang.html" title="Chapitre 42. Langages de procédures">Chapitre 42</a> et les chapitres
     suivants pour plus d'informations.
    </p><p>
     Il y a actuellement quatre langages de procédures disponibles dans la
     distribution <span class="productname">PostgreSQL</span> standard :
     <span class="application">PL/pgSQL</span>, <span class="application">PL/Tcl</span>,
     <span class="application">PL/Perl</span> et <span class="application">PL/Python</span>.

     Référez-vous au <a class="xref" href="xplang.html" title="Chapitre 42. Langages de procédures">Chapitre 42</a> pour plus d'informations. D'autres
     langages peuvent être définis par les utilisateurs. Les bases du
     développement d'un nouveau langage de procédures sont traitées dans le <a class="xref" href="plhandler.html" title="Chapitre 58. Écrire un gestionnaire de langage procédural">Chapitre 58</a>.
    </p></div>
