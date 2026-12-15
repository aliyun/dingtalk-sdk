// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkevent_1_0.models;

import com.aliyun.tea.*;

public class PushAppUserEventResponseBody extends TeaModel {
    @NameInMap("duplicate")
    public Boolean duplicate;

    @NameInMap("eventId")
    public String eventId;

    @NameInMap("status")
    public String status;

    public static PushAppUserEventResponseBody build(java.util.Map<String, ?> map) throws Exception {
        PushAppUserEventResponseBody self = new PushAppUserEventResponseBody();
        return TeaModel.build(map, self);
    }

    public PushAppUserEventResponseBody setDuplicate(Boolean duplicate) {
        this.duplicate = duplicate;
        return this;
    }
    public Boolean getDuplicate() {
        return this.duplicate;
    }

    public PushAppUserEventResponseBody setEventId(String eventId) {
        this.eventId = eventId;
        return this;
    }
    public String getEventId() {
        return this.eventId;
    }

    public PushAppUserEventResponseBody setStatus(String status) {
        this.status = status;
        return this;
    }
    public String getStatus() {
        return this.status;
    }

}
