import time
from opentelemetry import trace
from opentelemetry.sdk.trace import TracerProvider
from opentelemetry.sdk.trace.export import BatchSpanProcessor
from opentelemetry.exporter.otlp.proto.grpc.trace_exporter import OTLPSpanExporter
from opentelemetry.sdk.resources import Resource

# 1. Initialize the Tracer Provider with our official service name
resource = Resource(attributes={"service.name": "trust-score-service"})
provider = TracerProvider(resource=resource)
trace.set_tracer_provider(provider)

# 2. Setup the OTLP Exporter to point to your local running Jaeger instance
otlp_exporter = OTLPSpanExporter(endpoint="http://localhost:4317", insecure=True)

# 3. Add the processor to batch and ship spans automatically
span_processor = BatchSpanProcessor(otlp_exporter)
provider.add_span_processor(span_processor)

# 4. Get our tracer instance
tracer = trace.get_tracer(__name__)

# --- Simple Trust Score Functions ---

def validate_inputs():
    with tracer.start_as_current_span("Span_Input_Validation") as span:
        print("Executing Step 1: Validating metrics...")
        span.set_attribute("input.status", "CLEAN")
        time.sleep(0.1)

def normalize_weights():
    with tracer.start_as_current_span("Span_Weight_Normalization") as span:
        print("Executing Step 2: Normalizing system weights...")
        span.set_attribute("weights.balanced", True)
        time.sleep(0.1)

def calculate_metrics():
    with tracer.start_as_current_span("Span_Score_Calculation") as span:
        print("Executing Step 3: Computing math calculations...")
        score = 88.5
        span.set_attribute("final.calculated_score", score)
        time.sleep(0.2)
        return score

def generate_evidence():
    with tracer.start_as_current_span("Span_Evidence_Generation") as span:
        print("Executing Step 4: Compiling compliance proof...")
        span.set_attribute("evidence.saved", "YES")
        time.sleep(0.1)

def compute_verification_hash():
    with tracer.start_as_current_span("Span_Hash_Computation") as span:
        print("Executing Step 5: Generating secure verification seal...")
        span.set_attribute("hash.algorithm", "SHA-256")
        time.sleep(0.1)

# --- Main Pipeline Execution ---

def main():
    print("Starting Trust Score Pipeline Evaluation...")
    
    # The overall Parent Container
    with tracer.start_as_current_span("Parent_Trust_Score_Evaluation") as parent_span:
        parent_span.set_attribute("evaluation.type", "Automated AI Governance")
        
        # Run our 5 steps sequentially inside the parent context
        validate_inputs()
        normalize_weights()
        final_score = calculate_metrics()
        generate_evidence()
        compute_verification_hash()
        
        parent_span.set_attribute("system.verdict", "PASSED")
        print(f"Pipeline complete! Final Score: {final_score}")

if __name__ == "__main__":
    main()