---
title: "Chapitre 44. PL/Python -- Langage de procédures Python"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-node">PL/Python  --  Langage de procédures Python</span><div class="supported-versions">Supported Versions: <a href="../18/plpython.html">18</a> / <strong>17</strong> / <a href="../16/plpython.html">16</a> / <a href="../15/plpython.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="plperl-under-the-hood.html" title="43.8. PL/Perl sous le capot">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="server-programming.html" title="Partie V. Programmation serveur">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="plpython-funcs.html" title="44.1. Fonctions PL/Python">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">43.8. PL/Perl sous le capot </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 17.11">Sommaire</a></td><td width="40%" align="right" valign="top"> 44.1. Fonctions PL/Python</td></tr></table></div></div>

## Chapitre 44\. PL/Python \-\- Langage de procédures Python { id="PLPYTHON" }

<div class="pgContent"><div class="toc"><p><strong>Table des matières</strong></p><dl class="toc"><dt><span class="sect1"><a href="plpython-funcs.html">44.1. Fonctions PL/Python</a></span></dt><dt><span class="sect1"><a href="plpython-data.html">44.2. Valeur des données avec PL/Python</a></span></dt><dd><dl><dt><span class="sect2"><a href="plpython-data.html#PLPYTHON-DATA-TYPE-MAPPING">44.2.1. Type de données</a></span></dt><dt><span class="sect2"><a href="plpython-data.html#PLPYTHON-DATA-NULL">44.2.2. Null, None</a></span></dt><dt><span class="sect2"><a href="plpython-data.html#PLPYTHON-ARRAYS">44.2.3. Tableaux, Listes</a></span></dt><dt><span class="sect2"><a href="plpython-data.html#PLPYTHON-DATA-COMPOSITE-TYPES">44.2.4. Types composites</a></span></dt><dt><span class="sect2"><a href="plpython-data.html#PLPYTHON-DATA-SET-RETURNING-FUNCS">44.2.5. Fonctions renvoyant des ensembles</a></span></dt></dl></dd><dt><span class="sect1"><a href="plpython-sharing.html">44.3. Partage de données</a></span></dt><dt><span class="sect1"><a href="plpython-do.html">44.4. Blocs de code anonymes</a></span></dt><dt><span class="sect1"><a href="plpython-trigger.html">44.5. Fonctions de triggers</a></span></dt><dt><span class="sect1"><a href="plpython-database.html">44.6. Accès à la base de données</a></span></dt><dd><dl><dt><span class="sect2"><a href="plpython-database.html#PLPYTHON-DATABASE-ACCESS-FUNCS">44.6.1. Fonctions d'accès à la base de données</a></span></dt><dt><span class="sect2"><a href="plpython-database.html#PLPYTHON-TRAPPING">44.6.2. Récupérer les erreurs</a></span></dt></dl></dd><dt><span class="sect1"><a href="plpython-subtransaction.html">44.7. Sous-transactions explicites</a></span></dt><dd><dl><dt><span class="sect2"><a href="plpython-subtransaction.html#PLPYTHON-SUBTRANSACTION-CONTEXT-MANAGERS">44.7.1. Gestionnaires de contexte de sous-transaction</a></span></dt></dl></dd><dt><span class="sect1"><a href="plpython-transactions.html">44.8. Gestion des transactions</a></span></dt><dt><span class="sect1"><a href="plpython-util.html">44.9. Fonctions outils</a></span></dt><dt><span class="sect1"><a href="plpython-python23.html">44.10. Python 2 versus Python 3</a></span></dt><dt><span class="sect1"><a href="plpython-envar.html">44.11. Variables d'environnement</a></span></dt></dl></div><a id="id-1.8.11.2" class="indexterm"></a><a id="id-1.8.11.3" class="indexterm"></a><p>
  Le langage de procédures <span class="application">PL/Python</span> permet
  l'écriture de fonctions et de procédures <span class="productname">PostgreSQL</span> avec le
  <a class="ulink" href="https://www.python.org" target="_top">langage Python</a> (mais voir aussi
  <a class="xref" href="plpython-python23.html" title="44.10. Python 2 versus Python 3">Section 44.10</a>).
 </p><p>
  Pour installer PL/Python dans une base de données particulière, utilisez
  <code class="literal">CREATE EXTENSION plpython3u</code>.
 </p><div class="tip"><h3 class="title">Astuce</h3><p>
   Si un langage est installé dans <code class="literal">template1</code>, toutes les bases
   nouvellement créées se verront installées ce langage automatiquement.
  </p></div><p>
  PL/Python est seulement disponible en tant que langage <span class="quote">« <span class="quote">sans
   confiance</span> »</span>, ceci signifiant qu'il n'offre aucun moyen de restreindre
  ce que les utilisateurs en font). Il a donc été renommé en
  <code class="literal">plpython3u</code>. La variante de confiance
  <code class="literal">plpython</code> pourrait être de nouveau disponible dans le futur, si un
  nouveau mécanisme sécurisé d'exécution est développé dans Python. Le codeur
  d'une fonction dans PL/Python sans confiance doit faire attention à ce que
  cette fonction ne puisse pas être utilisée pour réaliser quelque chose qui
  n'est pas prévue car il sera possible de faire tout ce que peut faire un
  utilisateur connecté en tant qu'administrateur de la base de données. Seuls
  les superutilisateurs peuvent créer des fonctions dans des langages sans
  confiance comme <code class="literal">plpython3u</code>.
 </p><div class="note"><h3 class="title">Note</h3><p>
   Les utilisateurs des paquets sources doivent activer spécifiquement la
   construction de PL/Python lors des étapes d'installation (référez-vous aux
   instructions d'installation pour plus d'informations). Les utilisateurs de
   paquets binaires pourront trouver PL/Python dans un paquet séparé.
  </p></div></div>
