---
title: "36.3. Fonctions utilisateur"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-link"><a href="extend.html">Étendre <acronym class="acronym">SQL</acronym></a></span> » <span class="breadcrumb-node">Fonctions utilisateur</span><div class="supported-versions">Supported Versions: <a href="../18/xfunc.html">18</a> / <strong>17</strong> / <a href="../16/xfunc.html">16</a> / <a href="../15/xfunc.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="extend-type-system.html" title="36.2. Le système des types de PostgreSQL">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="extend.html" title="Chapitre 36. Étendre SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="xproc.html" title="36.4. Procédures utilisateur">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">36.2. Le système des types de <span class="productname">PostgreSQL</span> </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 17.11">Sommaire</a></td><td width="40%" align="right" valign="top"> 36.4. Procédures utilisateur</td></tr></table></div></div>

## 36\.3\. Fonctions utilisateur { id="XFUNC" }

<div class="pgContent"><a id="id-1.8.3.6.2" class="indexterm"></a><p>
  <span class="productname">PostgreSQL</span> propose quatre types de
  fonctions :

  </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>
     fonctions en langage de requête (fonctions écrites en <acronym class="acronym">SQL</acronym>,
     <a class="xref" href="xfunc-sql.html" title="36.5. Fonctions en langage de requêtes (SQL)">Section 36.5</a>)
    </p></li><li class="listitem"><p>
     fonctions en langage procédural (fonctions écrites, par exemple, en
     <span class="application">PL/pgSQL</span> ou <span class="application">PL/Tcl</span>,
     <a class="xref" href="xfunc-pl.html" title="36.8. Fonctions en langage de procédures">Section 36.8</a>)
    </p></li><li class="listitem"><p>
     fonctions internes (<a class="xref" href="xfunc-internal.html" title="36.9. Fonctions internes">Section 36.9</a>)
    </p></li><li class="listitem"><p>
     fonctions en langage C (<a class="xref" href="xfunc-c.html" title="36.10. Fonctions en langage C">Section 36.10</a>)
    </p></li></ul></div><p>
 </p><p>
  Chaque type de fonction peut accepter comme arguments (paramètres) des types
  de base, des types composites ou une combinaison de ceux-ci. De plus, chaque
  sorte de fonction peut renvoyer un type de base ou un type composite. Les
  fonctions pourraient aussi être définies pour renvoyer des ensembles de valeurs
  de base ou de valeurs composites.
 </p><p>
  De nombreuses sortes de fonctions peuvent accepter ou renvoyer certains
  pseudo-types (comme les types polymorphes) mais avec des fonctionnalités
  variées.
  Consultez la description de chaque type de fonction pour plus de détails.
 </p><p>
  Il est plus facile de définir des fonctions <acronym class="acronym">SQL</acronym> aussi
  allons-nous commencer par celles-ci. La plupart des concepts présentés pour
  les fonctions <acronym class="acronym">SQL</acronym> seront aussi gérés par les autres types
  de fonctions.
 </p><p>
  Lors de la lecture de ce chapitre, il peut être utile de consulter la page
  de référence de la commande <a class="link" href="sql-createfunction.html" title="CREATE FUNCTION"><code class="command">CREATE
  FUNCTION</code></a> pour mieux
  comprendre les exemples. Quelques exemples extraits de ce chapitre peuvent
  être trouvés dans les fichiers <code class="filename">funcs.sql</code> et
  <code class="filename">funcs.c</code> du répertoire du tutoriel de la distribution
  source de <span class="productname">PostgreSQL</span>.
 </p></div>
