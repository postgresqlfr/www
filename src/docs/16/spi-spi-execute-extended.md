<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>SPI_execute_extended</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="spi-spi-exec.html" title="SPI_exec" /><link rel="next" href="spi-spi-execute-with-args.html" title="SPI_execute_with_args" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-link"><a href="spi.html">Interface de programmation serveur</a></span> » <span class="breadcrumb-link"><a href="spi-interface.html">Fonctions d'interface</a></span> » <span class="breadcrumb-node">SPI_execute_extended</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="spi-spi-exec.html" title="SPI_exec">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="spi-interface.html" title="47.1. Fonctions d'interface">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="spi-spi-execute-with-args.html" title="SPI_execute_with_args">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">SPI_exec </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> SPI_execute_with_args</td></tr></table></div><div class="refentry" id="SPI-SPI-EXECUTE-EXTENDED"><div class="titlepage"></div><a id="id-1.8.12.8.6.1" class="indexterm"></a><div class="refnamediv"><h2><span class="refentrytitle">SPI_execute_extended</span></h2><p>SPI_execute_extended — Exécute une commande avec des paramètres hors ligne</p></div><div class="refsynopsisdiv"><h2>Synopsis</h2><pre class="synopsis">
int SPI_execute_extended(const char *<em class="parameter"><code>command</code></em>,
                         const SPIExecuteOptions * <em class="parameter"><code>options</code></em>)
</pre></div><div class="refsect1" id="id-1.8.12.8.6.5"><h2>Description</h2><p>
   <code class="function">SPI_execute_extended</code> exécute une commande qui peut inclure
   des références à des paramètres fournis en externe. Le texte de commande
   se réfère à un paramètre sous la forme <code class="literal">$<em class="replaceable"><code>n</code></em></code>,
   et l'objet <em class="parameter"><code>options-&gt;params</code></em> (si fourni) donne des informations sur
   les valeurs et le type de chacun des symboles.
   De nombreuses options d'exécution peuvent aussi être spécifiées dans la structure
   <em class="parameter"><code>options</code></em>
  </p><p>
   L'objet <em class="parameter"><code>options-&gt;params</code></em> doit normalement
   marquer chaque paramètre avec le drapeau <code class="literal">PARAM_FLAG_CONST</code>,
   dès qu'un plan unique est toujours utilisé pour cette requête.
  </p><p>
   Si <em class="parameter"><code>options-&gt;dest</code></em> n'est pas NULL, alors les lignes de
   résultats
   sont passées à cet objet lors de leur génération par l'exécuteur, au lieu
   d'être accumulées dans <code class="varname">SPI_tuptable</code>. Employer un objet
   <code class="literal">DestReceiver</code> fourni par l'appelant est particulièrement
   utile pour les requêtes qui peuvent générer de nombreuses lignes, dès lors que
   les données sont traitées à la volée au lieu de s'accumuler en mémoire.
  </p></div><div class="refsect1" id="id-1.8.12.8.6.6"><h2>Arguments</h2><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">const char * <em class="parameter"><code>command</code></em></code></span></dt><dd><p>
      Chaîne de caractères de la commande
     </p></dd><dt><span class="term"><code class="literal">const SPIExecuteOptions * <em class="parameter"><code>options</code></em></code></span></dt><dd><p>
      Structure contenant les arguments optionnels
     </p></dd></dl></div><p>
   Les codes appelants doivent toujours mettre à zéro l'entièreté de la
   structure <em class="parameter"><code>options</code></em>, et ensuite remplir les champs
   souhaités. Ceci permet d'assurer la compatibilité ascendante
   du code, car tous les champs ajoutés à la structure dans le futur
   seront définis comme étant rétrocompatibles s'ils sont mis à zéro.
   Les champs de <em class="parameter"><code>options</code></em> actuellement disponibles
   sont :
  </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">ParamListInfo <em class="parameter"><code>params</code></em></code></span></dt><dd><p>
      Structure de données contenant les types et valeurs des paramètres de
      requêtes ; NULL si aucun.
     </p></dd><dt><span class="term"><code class="literal">bool <em class="parameter"><code>read_only</code></em></code></span></dt><dd><p><code class="literal">true</code> pour les exécutions en lecture seule</p></dd><dt><span class="term"><code class="literal">bool <em class="parameter"><code>no_snapshots</code></em></code></span></dt><dd><p>
      à <code class="literal">true</code>, autorise l'exécution non atomique des
      instructions CALL et DO (mais ce champ est ignoré jusqu'à ce que le
      drapeau <code class="symbol">SPI_OPT_NONATOMIC</code> soit passé à
      <code class="function">SPI_connect_ext</code>)
     </p></dd><dt><span class="term"><code class="literal">bool <em class="parameter"><code>must_return_tuples</code></em></code></span></dt><dd><p>
      si <code class="literal">true</code>, lève une erreur si la requête n'est pas d'un
      type qui renvoie des lignes (ceci n'interdit pas le cas où elle
      pourrait renvoyer zéro ligne)
     </p></dd><dt><span class="term"><code class="literal">uint64 <em class="parameter"><code>tcount</code></em></code></span></dt><dd><p>
      Nombre maximum de lignes à retourner, ou <code class="literal">0</code> pour aucune
      limite
     </p></dd><dt><span class="term"><code class="literal">DestReceiver * <em class="parameter"><code>dest</code></em></code></span></dt><dd><p>
      L'objet <code class="literal">DestReceiver</code> qui recevra toutes les lignes
      émises par la requête ; si NULL, les lignes de résultats sont
      accumulés dans une structure <code class="varname">SPI_tuptable</code>, comme avec
      <code class="function">SPI_execute</code>
     </p></dd><dt><span class="term"><code class="literal">ResourceOwner <em class="parameter"><code>owner</code></em></code></span></dt><dd><p>
      Ce champ est présent pour la cohérence avec
      <code class="function">SPI_execute_plan_extended</code>, mais est ignoré, puisque
      le plan utilisé par <code class="function">SPI_execute_extended</code> n'est
      jamais sauvegardé.
     </p></dd></dl></div></div><div class="refsect1" id="id-1.8.12.8.6.7"><h2>Valeur de retour</h2><p>
   La valeur de retour est la même que pour <code class="function">SPI_execute</code>.
  </p><p>
   Quand <em class="parameter"><code>options-&gt;dest</code></em> est NULL,
   <code class="varname">SPI_processed</code> et <code class="varname">SPI_tuptable</code>
   sont affectés comme dans <code class="function">SPI_execute</code>.
   Quand <em class="parameter"><code>options-&gt;dest</code></em> n'est pas NULL,
   <code class="varname">SPI_processed</code> est mis à zéro et
   <code class="varname">SPI_tuptable</code> est mis à NULL. Si un comptage de lignes
   est requis, l'objet <code class="literal">DestReceiver</code> appelant doit s'en
   occuper.
  </p></div></div></div></body></html>