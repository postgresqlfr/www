<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>38.11. Informations d'optimisation de fonction</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="xfunc-c.html" title="38.10. Fonctions en langage C" /><link rel="next" href="xaggr.html" title="38.12. Agrégats utilisateur" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-link"><a href="extend.html">Étendre <acronym class="acronym">SQL</acronym></a></span> » <span class="breadcrumb-node">Informations d'optimisation de fonction</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="xfunc-c.html" title="38.10. Fonctions en langage C">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="extend.html" title="Chapitre 38. Étendre SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="xaggr.html" title="38.12. Agrégats utilisateur">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">38.10. Fonctions en langage C </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 38.12. Agrégats utilisateur</td></tr></table></div><div class="sect1" id="XFUNC-OPTIMIZATION"><div class="titlepage"><div><div><h2 class="title" style="clear: both">38.11. Informations d'optimisation de fonction <a href="#XFUNC-OPTIMIZATION" class="id_link">#</a></h2></div></div></div><a id="id-1.8.3.14.2" class="indexterm"></a><p>
     Par défaut, une fonction est juste une <span class="quote">« <span class="quote">boîte noire</span> »</span>
     dont la base de données connait très peu le comportement. De ce fait,
     il peut arriver que les requêtes utilisant la fonction se trouvent
     exécutées beaucoup moins efficacement qu'elles ne pourraient.
     Il est possible de fournir une connaissance supplémentaire qui aide
     le planificateur à optimiser les appels de fonctions.
    </p><p>
     Quelques indications basiques peuvent être données via les annotations
     déclaratives présentes dans la commande <a class="link" href="sql-createfunction.html" title="CREATE FUNCTION"><code class="command">CREATE FUNCTION</code></a>.
     La plus importante de celles-ci est la <a class="link" href="xfunc-volatility.html" title="38.7. Catégories de volatilité des fonctions">
      catégorie de volatilité</a> (<code class="literal">IMMUTABLE</code>, <code class="literal">STABLE</code>,
     ou <code class="literal">VOLATILE</code>) ; on doit toujours être très soucieux
     de la spécifier correctement lorsqu'on définit une fonction.
     La propriété de sûreté face au parallélisme (<code class="literal">PARALLEL
      UNSAFE</code>, <code class="literal">PARALLEL RESTRICTED</code>, ou
     <code class="literal">PARALLEL SAFE</code>) doit également être spécifiée
     pour espérer utiliser la fonction dans des requêtes parallélisées.
     Il peut aussi être utile de spécifier le coût estimé de l'exécution
     de la fonction, et le nombre de lignes qu'une fonction
     renvoyant un ensemble d'enregistrements est estimée renvoyer.
     Toutefois, la manière déclarative de spécifier ces deux informations
     ne permet seulement que de donner une valeur constante, ce qui est
     souvent inadéquat.
    </p><p>
     Il est aussi possible de rattacher une <em class="firstterm">fonction
      de support de planification</em> à une fonction appelable
     en SQL (appelée <em class="firstterm">fonction cible</em>), et
     ainsi de fournir sur la fonction cible une connaissance
     qui serait trop complexe à être représentée déclarativement.
     Les fonctions de support de planification doivent être écrites en
     C (alors que leurs fonctions cibles peuvent ne pas l'être), ce qui en
     fait une fonctionnalité avancée que relativement peu de personnes
     utiliseront.
    </p><p>
     Une fonction de support de planification doit avoir la signature SQL
     </p><pre class="programlisting">
supportfn(internal) returns internal
     </pre><p>
     Elle est rattachée à sa fonction cible en spécifiant la clause
     <code class="literal">SUPPORT</code> dans la création de la fonction cible.
    </p><p>
     Les détails de l'API des fonctions de support de planification
     se trouvent dans le fichier
     <code class="filename">src/include/nodes/supportnodes.h</code> dans le code
     source de <span class="productname">PostgreSQL</span>. Ici, on ne fournit
     qu'une vue d'ensemble de ce que les fonctions de support de planification
     peuvent faire.
     L'ensemble des demandes possibles adressables à une fonction de support
     est extensible, si bien que d'autres choses seront possibles dans
     des versions ultérieures.
    </p><p>
     Certains appels de fonctions peuvent être simplifiés lors de la
     planification en se basant sur les propriétés spécifiques de la fonction.
     Par exemple, <code class="literal">int4mul(n, 1)</code> pourrait être simplifié par
     <code class="literal">n</code>. Ce type de transformation peut être exécuté
     par une fonction de support de planification, en lui faisant implémenter
     le type de demande <code class="literal">SupportRequestSimplify</code>.
     La fonction de support va être appelée pour chaque instance de la
     fonction cible trouvée dans l'arbre d'analyse de la requête.
     Si elle trouve qu'un appel particulier peut être simplifié en
     une autre forme, elle est capable de construire et renvoyer
     un arbre d'analyse représentant cette expression. Cela fonctionnera
     automatiquement pour les opérateurs basés sur cette fonction,
     également  --  dans l'exemple juste ci-dessus, <code class="literal">n * 1</code>
     serait aussi simplifié en <code class="literal">n</code>.
     (Mais notez que c'est juste un exemple ; cette optimisation particulière
     n'est pas réellement mise en œuvre par <span class="productname">PostgreSQL</span>.)
     Nous ne garantissons pas que <span class="productname">PostgreSQL</span> n'appelera
     jamais la fonction cible dans les cas que la fonction de support pourrait
     simplifier. Assurez-vous d'une équivalence rigoureuse entre l'expression
     simplifiée et l'exécution réelle de la fonction cible.
    </p><p>
     Pour les fonctions cible qui renvoient un booléen, il est souvent utile
     d'estimer la fraction des lignes qui vont être sélectionnées par une clause
     <code class="literal">WHERE</code> utilisant cette fonction. Ceci est réalisable avec
     une fonction de support qui implémente le type de demande
     <code class="literal">SupportRequestSelectivity</code>.
    </p><p>
     Si le temps d'exécution d'une fonction cible est très dépendant
     de ses entrées, il peut être utile de fournir un coût d'exécution
     non constant pour celle-ci.
     Ceci est réalisable avec une fonction de support implémentant
     le type de demande <code class="literal">SupportRequestCost</code>.
    </p><p>
     Pour les fonctions cibles qui renvoient des ensembles de lignes,
     il est souvent utile de fournir une estimation non constante du
     nombre de lignes renvoyées.
     Ceci est réalisable avec une fonction de support implémentant
     le type de demande <code class="literal">SupportRequestRows</code>.
    </p><p>
     Pour les fonctions cibles qui renvoient un booléen, il est envisageable
     de convertir un appel de fonction au niveau d'un <code class="literal">WHERE</code> vers une ou
     plusieurs clauses d'un opérateur indexable. Ces clauses peuvent être
     exactement équivalentes à la condition de la fonction, ou bien elles peuvent
     être plus faibles (c'est-à-dire qu'elles peuvent accepter certaines
     valeurs que la condition via la fonction n'accepte pas).
     Dans ce dernier cas, la condition d'index est dite
     <em class="firstterm">avec perte</em>; elle peut toujours être utilisée
     pour un parcours d'index, mais la fonction devra être appelée pour chaque
     ligne renvoyée par l'index pour vérifier qu'elle satisfait la condition
     <code class="literal">WHERE</code>.
     Pour créer de telles conditions, la fonction de support doit implémenter
     le type de demande <code class="literal">SupportRequestIndexCondition</code>.
    </p></div></div></body></html>