// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkcard_1_0.models;

import com.aliyun.tea.*;

public class UpdateAICardRequest extends TeaModel {
    @NameInMap("a2uiAnnotations")
    public java.util.List<UpdateAICardRequestA2uiAnnotations> a2uiAnnotations;

    /**
     * <p>This parameter is required.</p>
     */
    @NameInMap("a2uiMessages")
    public java.util.List<String> a2uiMessages;

    /**
     * <p>This parameter is required.</p>
     * 
     * <strong>example:</strong>
     * <p>PROCESSING</p>
     */
    @NameInMap("flowStatus")
    public String flowStatus;

    /**
     * <p>This parameter is required.</p>
     * 
     * <strong>example:</strong>
     * <p>a2ui_order_001</p>
     */
    @NameInMap("outTrackId")
    public String outTrackId;

    /**
     * <p>This parameter is required.</p>
     * 
     * <strong>example:</strong>
     * <p>update_001</p>
     */
    @NameInMap("outUpdateId")
    public String outUpdateId;

    public static UpdateAICardRequest build(java.util.Map<String, ?> map) throws Exception {
        UpdateAICardRequest self = new UpdateAICardRequest();
        return TeaModel.build(map, self);
    }

    public UpdateAICardRequest setA2uiAnnotations(java.util.List<UpdateAICardRequestA2uiAnnotations> a2uiAnnotations) {
        this.a2uiAnnotations = a2uiAnnotations;
        return this;
    }
    public java.util.List<UpdateAICardRequestA2uiAnnotations> getA2uiAnnotations() {
        return this.a2uiAnnotations;
    }

    public UpdateAICardRequest setA2uiMessages(java.util.List<String> a2uiMessages) {
        this.a2uiMessages = a2uiMessages;
        return this;
    }
    public java.util.List<String> getA2uiMessages() {
        return this.a2uiMessages;
    }

    public UpdateAICardRequest setFlowStatus(String flowStatus) {
        this.flowStatus = flowStatus;
        return this;
    }
    public String getFlowStatus() {
        return this.flowStatus;
    }

    public UpdateAICardRequest setOutTrackId(String outTrackId) {
        this.outTrackId = outTrackId;
        return this;
    }
    public String getOutTrackId() {
        return this.outTrackId;
    }

    public UpdateAICardRequest setOutUpdateId(String outUpdateId) {
        this.outUpdateId = outUpdateId;
        return this;
    }
    public String getOutUpdateId() {
        return this.outUpdateId;
    }

    public static class UpdateAICardRequestA2uiAnnotations extends TeaModel {
        /**
         * <p>This parameter is required.</p>
         */
        @NameInMap("componentId")
        public String componentId;

        /**
         * <p>This parameter is required.</p>
         */
        @NameInMap("surfaceId")
        public String surfaceId;

        /**
         * <p>This parameter is required.</p>
         */
        @NameInMap("type")
        public String type;

        public static UpdateAICardRequestA2uiAnnotations build(java.util.Map<String, ?> map) throws Exception {
            UpdateAICardRequestA2uiAnnotations self = new UpdateAICardRequestA2uiAnnotations();
            return TeaModel.build(map, self);
        }

        public UpdateAICardRequestA2uiAnnotations setComponentId(String componentId) {
            this.componentId = componentId;
            return this;
        }
        public String getComponentId() {
            return this.componentId;
        }

        public UpdateAICardRequestA2uiAnnotations setSurfaceId(String surfaceId) {
            this.surfaceId = surfaceId;
            return this;
        }
        public String getSurfaceId() {
            return this.surfaceId;
        }

        public UpdateAICardRequestA2uiAnnotations setType(String type) {
            this.type = type;
            return this;
        }
        public String getType() {
            return this.type;
        }

    }

}
