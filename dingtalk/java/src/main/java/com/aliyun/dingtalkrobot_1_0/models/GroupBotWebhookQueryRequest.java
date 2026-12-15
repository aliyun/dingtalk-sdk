// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkrobot_1_0.models;

import com.aliyun.tea.*;

public class GroupBotWebhookQueryRequest extends TeaModel {
    /**
     * <p>This parameter is required.</p>
     * 
     * <strong>example:</strong>
     * <p>cidjknasndcbaXXXXX</p>
     */
    @NameInMap("openConversationId")
    public String openConversationId;

    public static GroupBotWebhookQueryRequest build(java.util.Map<String, ?> map) throws Exception {
        GroupBotWebhookQueryRequest self = new GroupBotWebhookQueryRequest();
        return TeaModel.build(map, self);
    }

    public GroupBotWebhookQueryRequest setOpenConversationId(String openConversationId) {
        this.openConversationId = openConversationId;
        return this;
    }
    public String getOpenConversationId() {
        return this.openConversationId;
    }

}
