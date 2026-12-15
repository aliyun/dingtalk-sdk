// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkevent_1_0.models;

import com.aliyun.tea.*;

public class PushAppUserEventRequest extends TeaModel {
    /**
     * <p>This parameter is required.</p>
     */
    @NameInMap("eventId")
    public String eventId;

    /**
     * <p>This parameter is required.</p>
     */
    @NameInMap("eventKey")
    public String eventKey;

    @NameInMap("occurredAt")
    public String occurredAt;

    /**
     * <p>This parameter is required.</p>
     */
    @NameInMap("payload")
    public Object payload;

    /**
     * <p>This parameter is required.</p>
     */
    @NameInMap("payloadSchemaVersion")
    public String payloadSchemaVersion;

    /**
     * <p>This parameter is required.</p>
     */
    @NameInMap("userIds")
    public java.util.List<String> userIds;

    public static PushAppUserEventRequest build(java.util.Map<String, ?> map) throws Exception {
        PushAppUserEventRequest self = new PushAppUserEventRequest();
        return TeaModel.build(map, self);
    }

    public PushAppUserEventRequest setEventId(String eventId) {
        this.eventId = eventId;
        return this;
    }
    public String getEventId() {
        return this.eventId;
    }

    public PushAppUserEventRequest setEventKey(String eventKey) {
        this.eventKey = eventKey;
        return this;
    }
    public String getEventKey() {
        return this.eventKey;
    }

    public PushAppUserEventRequest setOccurredAt(String occurredAt) {
        this.occurredAt = occurredAt;
        return this;
    }
    public String getOccurredAt() {
        return this.occurredAt;
    }

    public PushAppUserEventRequest setPayload(Object payload) {
        this.payload = payload;
        return this;
    }
    public Object getPayload() {
        return this.payload;
    }

    public PushAppUserEventRequest setPayloadSchemaVersion(String payloadSchemaVersion) {
        this.payloadSchemaVersion = payloadSchemaVersion;
        return this;
    }
    public String getPayloadSchemaVersion() {
        return this.payloadSchemaVersion;
    }

    public PushAppUserEventRequest setUserIds(java.util.List<String> userIds) {
        this.userIds = userIds;
        return this;
    }
    public java.util.List<String> getUserIds() {
        return this.userIds;
    }

}
