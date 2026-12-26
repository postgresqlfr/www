<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>Chapitre 58. Écrire un gestionnaire de langage procédural</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="nls-programmer.html" title="57.2. Pour le développeur" /><link rel="next" href="fdwhandler.html" title="Chapitre 59. Écrire un wrapper de données distantes" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-node">Écrire un gestionnaire de langage procédural</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="nls-programmer.html" title="57.2. Pour le développeur">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="internals.html" title="Partie VII. Internes">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="fdwhandler.html" title="Chapitre 59. Écrire un wrapper de données distantes">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">57.2. Pour le développeur </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> Chapitre 59. Écrire un wrapper de données distantes</td></tr></table></div><div class="chapter" id="PLHANDLER"><div class="titlepage"><div><div><h2 class="title">Chapitre 58. Écrire un gestionnaire de langage procédural</h2></div></div></div><a id="id-1.10.9.2" class="indexterm"></a><p>
  Tous les appels de fonctions écrites dans un langage autre que celui
  de l'interface <span class="quote">« <span class="quote">version 1</span> »</span> pour les langages compilés (ce qui
  inclut les fonctions dans les langages procéduraux utilisateur, les
  fonctions SQL), passent par une fonction spécifique au langage du
  <em class="firstterm">gestionnaire d'appels</em>.
  Le gestionnaire d'appels exécute la fonction de manière appropriée,
  par exemple en interprétant le code source fourni. Ce chapitre
  décrit l'écriture du gestionnaire d'appels d'un nouveau langage
  procédural.
 </p><p>
  Le gestionnaire d'appel d'un langage procédural est une fonction
  <span class="quote">« <span class="quote">normale</span> »</span> qui doit être écrite dans un langage compilé tel que
  le C, en utilisant l'interface version-1, et enregistrée sous
  <span class="productname">PostgreSQL</span> comme une fonction sans argument
  et retournant le type <code class="type">language_handler</code>. Ce pseudo-type spécial
  identifie la fonction comme gestionnaire d'appel et empêche son appel
  à partir des commandes SQL.
  Pour plus de détails sur les conventions d'appels et le chargement
  dynamique en langage C, voir <a class="xref" href="xfunc-c.html" title="38.10. Fonctions en langage C">Section 38.10</a>.
 </p><p>
  L'appel du gestionnaire d'appels est identique à celui de toute
  autre fonction : il reçoit un pointeur de <code class="type">structure</code>
  <code class="structname">FunctionCallInfoBaseData</code> qui contient les
  valeurs des arguments et d'autres informations de la fonction appelée.
  Il retourne un résultat <code class="type">Datum</code> (et, initialise
  le champ <code class="structfield">isnull</code> de la structure
  <code class="structname">FunctionCallInfoBaseData</code> si un résultat SQL NULL doit
  être retourné). La différence entre un gestionnaire d'appels et une
  fonction ordinaire se situe au niveau du champ
  <code class="structfield">flinfo-&gt;fn_oid</code> de la structure
  <code class="structname">FunctionCallInfoBaseData</code>. Dans le cas du gestionnaire
  d'appels, il contiendra l'OID de la fonction à appeler, et non pas celui du
  gestionnaire d'appels lui-même.
  Le gestionnaire d'appels utilise ce champ pour déterminer la
  fonction à exécuter. De plus, la liste d'arguments passée a été dressée
  à partir de la déclaration de la fonction cible, et non pas en
  fonction du gestionnaire d'appels.
 </p><p>
  C'est le gestionnaire d'appels qui récupère l'entrée de la
  fonction dans la table système <code class="classname">pg_proc</code> et
  analyse les types des arguments et de la valeur de retour de la fonction
  appelée. La clause <code class="literal">AS</code> de la commande
  <code class="command">CREATE FUNCTION</code> se situe dans la
  colonne <code class="literal">prosrc</code> de
  <code class="classname">pg_proc</code>. Il s'agit généralement du texte source du
  langage procédural lui-même (comme pour PL/Tcl) mais, en théorie, cela
  peut être un chemin vers un fichier ou tout ce qui indique
  au gestionnaire d'appels les détails des actions à effectuer.
 </p><p>
  Souvent, la même fonction est appelée plusieurs fois dans la même
  instruction SQL.
  L'utilisation du champ <code class="structfield">flinfo-&gt;fn_extra</code>
  évite au gestionnaire d'appels de répéter la recherche des informations
  concernant la fonction appelée. Ce champ, initialement
  <code class="symbol">NULL</code>, peut être configuré par le gestionnaire d'appels pour
  pointer sur l'information concernant la fonction appelée. Lors des appels
  suivants, si <code class="structfield">flinfo-&gt;fn_extra</code> est différent
  de <code class="symbol">NULL</code>, alors il peut être utilisé et l'étape de
  recherche d'information évitée. Le gestionnaire d'appels doit
  s'assurer que <code class="structfield">flinfo-&gt;fn_extra</code> pointe sur une
  zone mémoire qui restera allouée au moins jusqu'à la fin de la requête en
  cours, car une structure de données <code class="structname">FmgrInfo</code> peut
  être conservée aussi longtemps. Cela peut être obtenu par l'allocation
  des données supplémentaires dans le contexte mémoire spécifié par
  <code class="structfield">flinfo-&gt;fn_mcxt</code> ; de telles données
  ont la même espérance de vie que <code class="structname">FmgrInfo</code>.
  Le gestionnaire peut également choisir d'utiliser un contexte mémoire de
  plus longue espérance de vie de façon à
  mettre en cache sur plusieurs
  requêtes les informations concernant les définitions des fonctions.
 </p><p>
  Lorsqu'une fonction en langage procédural est appelée via un trigger,
  aucun argument ne lui est passé de façon traditionnelle mais le champ
  <code class="structfield">context</code> de
  <code class="structname">FunctionCallInfoBaseData</code> pointe sur une structure
  <code class="structname">TriggerData</code>. Il n'est pas
  <code class="symbol">NULL</code> comme c'est le cas dans les appels de fonctions standard.
  Un gestionnaire de langage doit fournir les mécanismes pour que les
  fonctions de langages procéduraux obtiennent les informations du
  trigger.
 </p><p>
  Un modèle de gestionnaire de langage procédural écrit sous la forme d'une
  extension C est fourni dans <code class="literal">src/test/modules/plsample</code>.
  C'est un exemple fonctionnel démontrant une façon de créer un tel
  gestionnaire, de traiter des paramètres et de renvoyer une valeur. Il
  suffit de remplacer les points de suspension par quelques milliers de
  lignes de code pour compléter ce modèle.
 </p><p>
  Lorsque la fonction du gestionnaire est compilée dans un module chargeable
  (voir <a class="xref" href="xfunc-c.html#DFUNC" title="38.10.5. Compiler et lier des fonctions chargées dynamiquement">Section 38.10.5</a>), les commandes suivantes enregistrent le langage
  procédural défini dans l'exemple :
  </p><pre class="programlisting">CREATE FUNCTION plsample_call_handler() RETURNS language_handler
    AS '<em class="replaceable"><code>nomfichier</code></em>'
    LANGUAGE C;
CREATE LANGUAGE plsample
    HANDLER plsample_call_handler;
  </pre><p>
 </p><p>
  Bien que fournir un gestionnaire d'appels est suffisant pour créer un
  langage de procédures minimal, il existe deux autres fonctions qui peuvent
  être fournies pour faciliter l'utilisation du langage. Ce sont les
  fonctions de validation (<em class="firstterm">validator</em>) et de
  traitement en ligne (<em class="firstterm">inline handler</em>). Une fonction
  de validation peut être fournie pour activer une vérification spécifique
  au langage lors du <a class="xref" href="sql-createfunction.html" title="CREATE FUNCTION"><span class="refentrytitle">CREATE FUNCTION</span></a>. Une fonction de
  traitement en ligne sera utilisé pour supporter les blocs de code anonymes
  exécutés via la commande <a class="xref" href="sql-do.html" title="DO"><span class="refentrytitle">DO</span></a>.
 </p><p>
  Si une fonction de validation est fournie par un langage de procédures,
  elle doit être déclarée comme une fonction prenant un seul paramètre, de
  type <code class="type">oid</code>. Le résultat de la validation est ignoré, donc elle
  peut renvoyer le type <code class="type">void</code>. La fonction de validation sera
  appelée à la fin de la commande <code class="command">CREATE FUNCTION</code> qui a
  créé ou mis à jour une fonction écrite dans ce langage. L'OID passé en
  argument est l'OID de la fonction, disponible dans le catalogue
  <code class="classname">pg_proc</code>. La fonction de validation doit récupérer
  cette ligne de la façon habituelle et réaliser les vérifications
  appropriées. Tout d'abord, elle appelle
  <code class="function">CheckFunctionValidatorAccess()</code> pour diagnostiquer les
  appels explicites au validateur que l'utilisateur ne peut pas réaliser
  via <code class="command">CREATE FUNCTION</code>.
  Les vérifications typiques incluent la vérification du
  support des types en arguments et en sortie, ainsi que la vérification
  syntaxique du corps de la requête pour ce langage. Si la fonction de
  validation est satisfait par la fonction, elle quitte sans erreur. Si, par
  contre, elle trouve une erreur, elle doit rapporter cette erreur au travers
  du mécanisme <code class="function">ereport()</code> standard. Renvoyer une erreur
  forcera une annulation de la transaction et empêchera du même coup
  l'enregistrement de la fonction dont la définition est erronée.
 </p><p>
  Les fonctions de validation devraient typiquement accepter le paramètre
  <a class="xref" href="runtime-config-client.html#GUC-CHECK-FUNCTION-BODIES">check_function_bodies</a> : s'il est désactivé,
  alors toute vérification coûteuse ou spécifique au contexte devrait être
  abandonnée. Si le langage permet l'exécution de code à la compilation,
  le validateur doit supprimer les vérifications qui impliquerait une
  telle exécution. En particulier, ce paramètre est désactivé par
  <span class="application">pg_dump</span>, pour qu'il puisse charger le langage
  de procédures sans avoir à s'inquiéter des effets de bord et des dépendances
  possibles dans le
  corps des procédures stockées avec d'autres objets de la base de données.
  (À cause de cela, le gestionnaire d'appels doit éviter de supposer que la
  fonction de validation a vérifié complètement la fonction. Le but d'avoir
  une fonction de validation n'est pas d'éviter au gestionnaire d'appels de
  faire des vérifications, mais plutôt de notifier immédiatement à
  l'utilisateur si des erreurs évidentes apparaissent dans la commande
  <code class="command">CREATE FUNCTION</code>.)
  Bien que le choix de ce qui est à vérifier est laissé à la discrétion de la
  fonction de validation, il faut noter que le code de <code class="command">CREATE
   FUNCTION</code> exécute seulement les clauses <code class="literal">SET</code>
  attachées à la fonction quand le paramètre
  <code class="varname">check_function_bodies</code> est activé. Du coup, les vérifications
  dont les résultats pourraient être affectés par les paramètres en question
  doivent être ignorées quand <code class="varname">check_function_bodies</code> est
  désactivé pour éviter des échecs erronés lors du chargement d'une sauvegarde.
 </p><p>
  Si une fonction de traitement en ligne est fournie au langage de
  procédures, elle doit être déclarée comme une fonction acceptant un seul
  paramètre de type <code class="type">internal</code>. Le résultat de la fonction de
  traitement en ligne est ignoré, donc elle peut renvoyer le type
  <code class="type">void</code>. Elle sera appelée quand une instruction
  <code class="command">DO</code> est exécutée pour ce langage. Le paramètre qui lui
  est fourni est un pointeur vers une structure
  <code class="structname">InlineCodeBlock</code>, structure contenant des
  informations sur les paramètres de l'instruction <code class="command">DO</code>, en
  particulier le texte du bloc de code anonyme à exécuter. La fonction doit
  exécuter ce code.
 </p><p>
  Il est recommandé de placer toutes les déclarations de fonctions ainsi que
  la commande <code class="command">CREATE LANGUAGE</code> dans une
  <em class="firstterm">extension</em> pour qu'une simple commande
  <code class="command">CREATE EXTENSION</code> suffise à installer le langage. Voir
  <a class="xref" href="extend-extensions.html" title="38.17. Empaqueter des objets dans une extension">Section 38.17</a> pour plus d'informations sur
  l'écriture d'extensions.
 </p><p>
  Les langages procéduraux inclus dans la distribution standard sont de
  bons points de départ à l'écriture de son propre gestionnaire
  de langage. Les sources se trouvent dans le répertoire <code class="filename">src/pl</code>.
  La page de référence de <a class="xref" href="sql-createlanguage.html" title="CREATE LANGUAGE"><span class="refentrytitle">CREATE LANGUAGE</span></a> contient aussi
  certains détails utiles.
 </p></div></div></body></html>