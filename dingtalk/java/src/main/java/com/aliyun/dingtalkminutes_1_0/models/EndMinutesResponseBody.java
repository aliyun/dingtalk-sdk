// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkminutes_1_0.models;

import com.aliyun.tea.*;

public class EndMinutesResponseBody extends TeaModel {
    @NameInMap("status")
    public Integer status;

    @NameInMap("taskUuid")
    public String taskUuid;

    public static EndMinutesResponseBody build(java.util.Map<String, ?> map) throws Exception {
        EndMinutesResponseBody self = new EndMinutesResponseBody();
        return TeaModel.build(map, self);
    }

    public EndMinutesResponseBody setStatus(Integer status) {
        this.status = status;
        return this;
    }
    public Integer getStatus() {
        return this.status;
    }

    public EndMinutesResponseBody setTaskUuid(String taskUuid) {
        this.taskUuid = taskUuid;
        return this;
    }
    public String getTaskUuid() {
        return this.taskUuid;
    }

}
