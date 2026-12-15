// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkdvi_1_0.models;

import com.aliyun.tea.*;

public class GetKanjianTaskRequest extends TeaModel {
    /**
     * <p>This parameter is required.</p>
     * 
     * <strong>example:</strong>
     * <p>task0001</p>
     */
    @NameInMap("taskId")
    public String taskId;

    public static GetKanjianTaskRequest build(java.util.Map<String, ?> map) throws Exception {
        GetKanjianTaskRequest self = new GetKanjianTaskRequest();
        return TeaModel.build(map, self);
    }

    public GetKanjianTaskRequest setTaskId(String taskId) {
        this.taskId = taskId;
        return this;
    }
    public String getTaskId() {
        return this.taskId;
    }

}
