// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkrobot_1_0.models;

import com.aliyun.tea.*;

public class GroupBotWebhookQueryResponseBody extends TeaModel {
    @NameInMap("chatbotInstanceVOList")
    public java.util.List<GroupBotWebhookQueryResponseBodyChatbotInstanceVOList> chatbotInstanceVOList;

    public static GroupBotWebhookQueryResponseBody build(java.util.Map<String, ?> map) throws Exception {
        GroupBotWebhookQueryResponseBody self = new GroupBotWebhookQueryResponseBody();
        return TeaModel.build(map, self);
    }

    public GroupBotWebhookQueryResponseBody setChatbotInstanceVOList(java.util.List<GroupBotWebhookQueryResponseBodyChatbotInstanceVOList> chatbotInstanceVOList) {
        this.chatbotInstanceVOList = chatbotInstanceVOList;
        return this;
    }
    public java.util.List<GroupBotWebhookQueryResponseBodyChatbotInstanceVOList> getChatbotInstanceVOList() {
        return this.chatbotInstanceVOList;
    }

    public static class GroupBotWebhookQueryResponseBodyChatbotInstanceVOList extends TeaModel {
        @NameInMap("creatorUserId")
        public String creatorUserId;

        @NameInMap("downloadIconURL")
        public String downloadIconURL;

        @NameInMap("name")
        public String name;

        @NameInMap("openRobotType")
        public Integer openRobotType;

        @NameInMap("robotCode")
        public String robotCode;

        @NameInMap("webhook")
        public String webhook;

        public static GroupBotWebhookQueryResponseBodyChatbotInstanceVOList build(java.util.Map<String, ?> map) throws Exception {
            GroupBotWebhookQueryResponseBodyChatbotInstanceVOList self = new GroupBotWebhookQueryResponseBodyChatbotInstanceVOList();
            return TeaModel.build(map, self);
        }

        public GroupBotWebhookQueryResponseBodyChatbotInstanceVOList setCreatorUserId(String creatorUserId) {
            this.creatorUserId = creatorUserId;
            return this;
        }
        public String getCreatorUserId() {
            return this.creatorUserId;
        }

        public GroupBotWebhookQueryResponseBodyChatbotInstanceVOList setDownloadIconURL(String downloadIconURL) {
            this.downloadIconURL = downloadIconURL;
            return this;
        }
        public String getDownloadIconURL() {
            return this.downloadIconURL;
        }

        public GroupBotWebhookQueryResponseBodyChatbotInstanceVOList setName(String name) {
            this.name = name;
            return this;
        }
        public String getName() {
            return this.name;
        }

        public GroupBotWebhookQueryResponseBodyChatbotInstanceVOList setOpenRobotType(Integer openRobotType) {
            this.openRobotType = openRobotType;
            return this;
        }
        public Integer getOpenRobotType() {
            return this.openRobotType;
        }

        public GroupBotWebhookQueryResponseBodyChatbotInstanceVOList setRobotCode(String robotCode) {
            this.robotCode = robotCode;
            return this;
        }
        public String getRobotCode() {
            return this.robotCode;
        }

        public GroupBotWebhookQueryResponseBodyChatbotInstanceVOList setWebhook(String webhook) {
            this.webhook = webhook;
            return this;
        }
        public String getWebhook() {
            return this.webhook;
        }

    }

}
