using Microsoft.AnalysisServices.Tabular;

if (args.Length != 1 || !Directory.Exists(args[0]))
    throw new ArgumentException("Pass the semantic model definition directory.");

var database = TmdlSerializer.DeserializeDatabaseFromFolder(Path.GetFullPath(args[0]));
Console.WriteLine($"TMDL OK: {database.Model.Tables.Count} tables, {database.Model.Relationships.Count} relationships");
