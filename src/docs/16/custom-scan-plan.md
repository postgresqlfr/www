<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>61.2. Créer des parcours de plans personnalisés</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="custom-scan-path.html" title="61.1. Créer des parcours de chemin personnalisés" /><link rel="next" href="custom-scan-execution.html" title="61.3. Exécution de parcours personnalisés" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="custom-scan.html">Écrire un module de parcours personnalisé</a></span> » <span class="breadcrumb-node">Créer des parcours de plans personnalisés</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="custom-scan-path.html" title="61.1. Créer des parcours de chemin personnalisés">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="custom-scan.html" title="Chapitre 61. Écrire un module de parcours personnalisé">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="custom-scan-execution.html" title="61.3. Exécution de parcours personnalisés">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">61.1. Créer des parcours de chemin personnalisés </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 61.3. Exécution de parcours personnalisés</td></tr></table></div><div class="sect1" id="CUSTOM-SCAN-PLAN"><div class="titlepage"><div><div><h2 class="title" style="clear: both">61.2. Créer des parcours de plans personnalisés <a href="#CUSTOM-SCAN-PLAN" class="id_link">#</a></h2></div></div></div><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="custom-scan-plan.html#CUSTOM-SCAN-PLAN-CALLBACKS">61.2.1. Fonctions callbacks d'un plan de parcours personnalisé</a></span></dt></dl></div><p>
   Un parcours personnalisé est représenté dans un arbre de plans
   finalisé en utilisant la structure suivante :
   </p><pre class="programlisting">
typedef struct CustomScan
{
    Scan      scan;
    uint32    flags;
    List     *custom_plans;
    List     *custom_exprs;
    List     *custom_private;
    List     *custom_scan_tlist;
    Bitmapset *custom_relids;
    const CustomScanMethods *methods;
} CustomScan;
   </pre><p>
  </p><p>
   <code class="structfield">scan</code> doit être initialisé
   comme pour tous les autres parcours, y compris le coût
   estimé, les listes cibles, les qualifications, et ainsi de
   suite. <code class="structfield">flags</code> est un masque de bits avec la
   même signification que dans <code class="structname">CustomPath</code>.
   <code class="structfield">custom_plans</code> peut
   être utilisé pour stocker des nœuds enfants de type
   <code class="structname">Plan</code>. <code class="structfield">custom_exprs</code>
   devrait être utilisé pour stocker des arbres d'expressions
   qui devront être corrigés par <code class="filename">setrefs.c</code>
   et <code class="filename">subselect.c</code>, tandis que
   <code class="structfield">custom_private</code> devrait être
   utilisé pour stocker d'autres données privées qui sont
   seulement utilisées par le module de parcours personnalisé
   lui-même. <code class="structfield">custom_scan_tlist</code> peut être
   à NIL lors du parcours d'une relation de base, indiquant que le
   parcours personnalisé renvoie des lignes parcourues qui correspondent
   au type des lignes de la relation de base. Dans le cas contraire,
   il s'agit d'une liste de cibles décrivant les lignes actuellement
   parcourues. <code class="structfield">custom_scan_tlist</code> devrait être
   fourni pour les jointures, et peut être fourni pour les parcours
   dont le module de parcours personnalisé peut calculer certaines
   expressions non variables. <code class="structfield">custom_relids</code>
   est positionné par le code du serveur sur l'ensemble des relations
   (index de l'ensemble des tables) que ce nœud de parcours gère ; sauf
   lorsque ce parcours remplace une jointure, il aura alors un seul
   membre. <code class="structfield">methods</code> doit pointer sur un objet
   (généralement alloué statiquement) implémentant les méthodes
   requises d'un parcours personnalisé, lesquelles sont détaillées
   ci-dessous.
  </p><p>
   Lorsqu'un <code class="structname">CustomScan</code> parcourt une simple
   relation, <code class="structfield">scan.scanrelid</code> doit être l'index
   dans l'ensemble des tables de la table à parcourir. Lorsqu'il
   remplace une jointure, <code class="structfield">scan.scanrelid</code>
   devrait être à zéro.
  </p><p>
   Les arbres de plan doivent pouvoir être dupliqués en utilisant
   la fonction <code class="function">copyObject</code>, aussi les données
   stockées dans les champs <span class="quote">« <span class="quote">custom</span> »</span> doivent consister
   en des nœuds que cette fonction peut gérer. De plus, les
   modules de parcours personnalisés ne peuvent pas substituer une
   structure plus large qui incorporerait une structure de type
   <code class="structname">CustomScan</code>, comme il est possible
   pour les structures <code class="structname">CustomPath</code> ou
   <code class="structname">CustomScanState</code>.
  </p><div class="sect2" id="CUSTOM-SCAN-PLAN-CALLBACKS"><div class="titlepage"><div><div><h3 class="title">61.2.1. Fonctions callbacks d'un plan de parcours personnalisé <a href="#CUSTOM-SCAN-PLAN-CALLBACKS" class="id_link">#</a></h3></div></div></div><p>
    </p><pre class="programlisting">
Node *(*CreateCustomScanState) (CustomScan *cscan);
    </pre><p>
    Alloue une structure <code class="structname">CustomScanState</code>
    pour ce <code class="structname">CustomScan</code>. L'allocation actuelle
    sera souvent plus grande que requis pour une structure ordinaire
    <code class="structname">CustomScanState</code> car beaucoup de modules
    voudront incorporer celui-ci comme le premier champ d'une structure
    plus large. La valeur renvoyée doit avoir la marque du nœud et le
    champ <code class="structfield">methods</code> positionnés correctement, les
    autres champs devraient être laissés à zéro à ce stade ; après que
    la fonction <code class="function">ExecInitCustomScan</code> ait effectué une
    initialisation basique, la fonction <code class="function">BeginCustomScan</code>
    sera appelée pour permettre au module de parcours personnalisé
    d'effectuer ce qu'il a besoin de faire.
   </p></div></div></div></body></html>