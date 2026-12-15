// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkminutes_1_0.models;

import com.aliyun.tea.*;

public class SendSmartDeviceRecordCommandRequest extends TeaModel {
    /**
     * <p>This parameter is required.</p>
     */
    @NameInMap("action")
    public String action;

    @NameInMap("attributes")
    public java.util.Map<String, String> attributes;

    @NameInMap("expireTime")
    public Long expireTime;

    /**
     * <p>This parameter is required.</p>
     */
    @NameInMap("sn")
    public String sn;

    /**
     * <p>This parameter is required.</p>
     */
    @NameInMap("taskType")
    public Integer taskType;

    public static SendSmartDeviceRecordCommandRequest build(java.util.Map<String, ?> map) throws Exception {
        SendSmartDeviceRecordCommandRequest self = new SendSmartDeviceRecordCommandRequest();
        return TeaModel.build(map, self);
    }

    public SendSmartDeviceRecordCommandRequest setAction(String action) {
        this.action = action;
        return this;
    }
    public String getAction() {
        return this.action;
    }

    public SendSmartDeviceRecordCommandRequest setAttributes(java.util.Map<String, String> attributes) {
        this.attributes = attributes;
        return this;
    }
    public java.util.Map<String, String> getAttributes() {
        return this.attributes;
    }

    public SendSmartDeviceRecordCommandRequest setExpireTime(Long expireTime) {
        this.expireTime = expireTime;
        return this;
    }
    public Long getExpireTime() {
        return this.expireTime;
    }

    public SendSmartDeviceRecordCommandRequest setSn(String sn) {
        this.sn = sn;
        return this;
    }
    public String getSn() {
        return this.sn;
    }

    public SendSmartDeviceRecordCommandRequest setTaskType(Integer taskType) {
        this.taskType = taskType;
        return this;
    }
    public Integer getTaskType() {
        return this.taskType;
    }

}
